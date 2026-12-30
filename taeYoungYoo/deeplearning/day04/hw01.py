# Model 개선

import torch
import torch.nn as nn
import torch.optim as optim

from torchvision import datasets, transforms
from torch.utils.data import DataLoader

import matplotlib.pyplot as plt


# ============================================================
# 0. 기본 설정
# ============================================================

torch.manual_seed(42)

BATCH_SIZE = 64
LEARNING_RATE = 0.001
EPOCHS = 5


# ============================================================
# 1. Dataset / DataLoader 준비
# ============================================================

transform = transforms.ToTensor()

train_dataset = datasets.MNIST(
    root="./data",
    train=True,
    download=True,
    transform=transform
)

test_dataset = datasets.MNIST(
    root="./data",
    train=False,
    download=True,
    transform=transform
)


train_loader = DataLoader(
    train_dataset,
    batch_size=BATCH_SIZE,
    shuffle=True
)

test_loader = DataLoader(
    test_dataset,
    batch_size=BATCH_SIZE,
    shuffle=False
)


print("=" * 60)
print("Dataset 확인")
print("=" * 60)

print("Train Dataset :", len(train_dataset))
print("Test Dataset  :", len(test_dataset))

print()


# ============================================================
# 2. Baseline Model 정의
# ============================================================

class BaselineModel(nn.Module):

    def __init__(self):
        super().__init__()

        self.fc1 = nn.Linear(
            784,
            128
        )

        self.relu = nn.ReLU()

        self.fc2 = nn.Linear(
            128,
            10
        )

    def forward(self, x):

        # [Batch, 1, 28, 28]
        #       ↓
        # [Batch, 784]

        x = x.view(
            x.size(0),
            -1
        )

        x = self.fc1(x)

        x = self.relu(x)

        x = self.fc2(x)

        return x


# ============================================================
# 3. Improved Model 정의
#    BatchNorm + Dropout
# ============================================================

class ImprovedModel(nn.Module):

    def __init__(self):
        super().__init__()

        self.fc1 = nn.Linear(
            784,
            128
        )

        self.bn1 = nn.BatchNorm1d(
            128
        )

        self.relu = nn.ReLU()

        self.dropout = nn.Dropout(
            p=0.3
        )

        self.fc2 = nn.Linear(
            128,
            10
        )

    def forward(self, x):

        # Flatten
        x = x.view(
            x.size(0),
            -1
        )

        # Linear
        x = self.fc1(x)

        # Batch Normalization
        x = self.bn1(x)

        # Activation
        x = self.relu(x)

        # Dropout
        x = self.dropout(x)

        # Output
        x = self.fc2(x)

        return x


# ============================================================
# 4. Training 함수
# ============================================================

def train_model(
        model,
        train_loader,
        criterion,
        optimizer,
        epochs,
        model_name="Model"
):

    loss_history = []

    print()
    print("=" * 60)
    print(f"{model_name} Training")
    print("=" * 60)

    for epoch in range(epochs):

        # Training Mode
        model.train()

        epoch_loss = 0.0

        for x_batch, y_batch in train_loader:

            # ----------------------------------------
            # 1. Gradient 초기화
            # ----------------------------------------

            optimizer.zero_grad()

            # ----------------------------------------
            # 2. Forward
            # ----------------------------------------

            prediction = model(
                x_batch
            )

            # ----------------------------------------
            # 3. Loss 계산
            # ----------------------------------------

            loss = criterion(
                prediction,
                y_batch
            )

            # ----------------------------------------
            # 4. Backward
            # ----------------------------------------

            loss.backward()

            # ----------------------------------------
            # 5. Parameter Update
            # ----------------------------------------

            optimizer.step()

            # Batch Loss 누적
            epoch_loss += loss.item()


        # Epoch 평균 Loss
        avg_loss = (
            epoch_loss
            / len(train_loader)
        )

        loss_history.append(
            avg_loss
        )

        print(
            f"Epoch [{epoch + 1}/{epochs}] "
            f"Loss: {avg_loss:.4f}"
        )


    return loss_history


# ============================================================
# 5. Evaluation 함수
# ============================================================

def evaluate_model(
        model,
        data_loader,
        criterion
):

    # Evaluation Mode
    model.eval()

    total_loss = 0.0

    correct = 0
    total = 0


    # Gradient 계산 비활성화
    with torch.no_grad():

        for x_batch, y_batch in data_loader:

            # Forward
            output = model(
                x_batch
            )

            # Loss
            loss = criterion(
                output,
                y_batch
            )

            total_loss += loss.item()


            # Prediction
            prediction = output.argmax(
                dim=1
            )


            # 맞은 Sample 개수
            correct += (
                prediction
                == y_batch
            ).sum().item()


            # 전체 Sample 개수
            total += y_batch.size(0)


    avg_loss = (
        total_loss
        / len(data_loader)
    )


    accuracy = (
        correct
        / total
        * 100
    )


    return (
        avg_loss,
        accuracy
    )


# ============================================================
# Step 1
# Baseline Model 준비
# ============================================================

baseline_model = BaselineModel()

print("=" * 60)
print("Baseline Model")
print("=" * 60)

print(
    baseline_model
)

print()


# ============================================================
# Step 2
# Baseline Training
# ============================================================

criterion = nn.CrossEntropyLoss()

baseline_optimizer = optim.Adam(
    baseline_model.parameters(),
    lr=LEARNING_RATE
)


baseline_losses = train_model(
    model=baseline_model,
    train_loader=train_loader,
    criterion=criterion,
    optimizer=baseline_optimizer,
    epochs=EPOCHS,
    model_name="Baseline Model"
)


# ============================================================
# Step 3
# Baseline Evaluation
# ============================================================

baseline_train_loss, baseline_train_acc = evaluate_model(
    baseline_model,
    train_loader,
    criterion
)

baseline_test_loss, baseline_test_acc = evaluate_model(
    baseline_model,
    test_loader,
    criterion
)


baseline_gap = (
    baseline_train_acc
    - baseline_test_acc
)


print()
print("=" * 60)
print("Baseline Evaluation")
print("=" * 60)

print(
    f"Train Loss     : "
    f"{baseline_train_loss:.4f}"
)

print(
    f"Train Accuracy : "
    f"{baseline_train_acc:.2f}%"
)

print(
    f"Test Loss      : "
    f"{baseline_test_loss:.4f}"
)

print(
    f"Test Accuracy  : "
    f"{baseline_test_acc:.2f}%"
)

print(
    f"Train/Test Gap : "
    f"{baseline_gap:.2f}%"
)


# ============================================================
# Step 4
# 개선안 선택
#
# BatchNorm + Dropout
# ============================================================

improved_model = ImprovedModel()


print()
print("=" * 60)
print("Improved Model")
print("=" * 60)

print(
    improved_model
)


# ============================================================
# Step 5
# Improved Model Training
# ============================================================

improved_optimizer = optim.Adam(
    improved_model.parameters(),
    lr=LEARNING_RATE
)


improved_losses = train_model(
    model=improved_model,
    train_loader=train_loader,
    criterion=criterion,
    optimizer=improved_optimizer,
    epochs=EPOCHS,
    model_name="Improved Model"
)


# ============================================================
# Step 6
# Improved Model Evaluation
# ============================================================

improved_train_loss, improved_train_acc = evaluate_model(
    improved_model,
    train_loader,
    criterion
)

improved_test_loss, improved_test_acc = evaluate_model(
    improved_model,
    test_loader,
    criterion
)


improved_gap = (
    improved_train_acc
    - improved_test_acc
)


print()
print("=" * 60)
print("Improved Model Evaluation")
print("=" * 60)

print(
    f"Train Loss     : "
    f"{improved_train_loss:.4f}"
)

print(
    f"Train Accuracy : "
    f"{improved_train_acc:.2f}%"
)

print(
    f"Test Loss      : "
    f"{improved_test_loss:.4f}"
)

print(
    f"Test Accuracy  : "
    f"{improved_test_acc:.2f}%"
)

print(
    f"Train/Test Gap : "
    f"{improved_gap:.2f}%"
)


# ============================================================
# Step 7
# 결과 비교
# ============================================================

print()
print("=" * 75)
print("Baseline vs Improved Model")
print("=" * 75)


print(
    f"{'Model':<15}"
    f"{'Train Loss':>12}"
    f"{'Test Loss':>12}"
    f"{'Train Acc':>12}"
    f"{'Test Acc':>12}"
    f"{'Gap':>10}"
)

print("-" * 75)


print(
    f"{'Baseline':<15}"
    f"{baseline_train_loss:>12.4f}"
    f"{baseline_test_loss:>12.4f}"
    f"{baseline_train_acc:>11.2f}%"
    f"{baseline_test_acc:>11.2f}%"
    f"{baseline_gap:>9.2f}%"
)


print(
    f"{'Improved':<15}"
    f"{improved_train_loss:>12.4f}"
    f"{improved_test_loss:>12.4f}"
    f"{improved_train_acc:>11.2f}%"
    f"{improved_test_acc:>11.2f}%"
    f"{improved_gap:>9.2f}%"
)


# ============================================================
# Test Accuracy 변화
# ============================================================

accuracy_change = (
    improved_test_acc
    - baseline_test_acc
)

loss_change = (
    improved_test_loss
    - baseline_test_loss
)


print()
print("=" * 60)
print("개선 결과")
print("=" * 60)


print(
    f"Test Accuracy 변화 : "
    f"{accuracy_change:+.2f}%"
)

print(
    f"Test Loss 변화     : "
    f"{loss_change:+.4f}"
)


# ============================================================
# 간단한 결과 판단
# ============================================================

if improved_test_acc > baseline_test_acc:

    print(
        "→ Improved Model의 "
        "Test Accuracy가 향상되었습니다."
    )

elif improved_test_acc < baseline_test_acc:

    print(
        "→ Improved Model의 "
        "Test Accuracy가 낮아졌습니다."
    )

else:

    print(
        "→ Test Accuracy는 동일합니다."
    )


if improved_gap < baseline_gap:

    print(
        "→ Train/Test Gap이 감소했습니다."
    )

else:

    print(
        "→ Train/Test Gap이 증가했거나 "
        "비슷합니다."
    )


# ============================================================
# Step 8
# Training Loss Curve 비교
# ============================================================

plt.figure(
    figsize=(8, 5)
)


plt.plot(
    range(1, EPOCHS + 1),
    baseline_losses,
    marker="o",
    label="Baseline"
)


plt.plot(
    range(1, EPOCHS + 1),
    improved_losses,
    marker="o",
    label="Improved"
)


plt.xlabel(
    "Epoch"
)

plt.ylabel(
    "Training Loss"
)

plt.title(
    "Baseline vs Improved Training Loss"
)

plt.legend()

plt.grid()

plt.show()

