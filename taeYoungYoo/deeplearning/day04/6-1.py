#  Mini 실습: Baseline Model

import torch
import torch.nn as nn
import torch.optim as optim

from torchvision import datasets, transforms
from torch.utils.data import DataLoader


# ============================================================
# 1. Seed 설정
# ============================================================
torch.manual_seed(42)


# ============================================================
# 2. MNIST Dataset 준비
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


# ============================================================
# 3. DataLoader 준비
# ============================================================
train_loader = DataLoader(
    train_dataset,
    batch_size=64,
    shuffle=True
)

test_loader = DataLoader(
    test_dataset,
    batch_size=64,
    shuffle=False
)


# ============================================================
# 4. Baseline Model 정의
# ============================================================
baseline_model = nn.Sequential(
    nn.Flatten(),
    nn.Linear(784, 128),
    nn.ReLU(),
    nn.Linear(128, 10)
)

print("===== Baseline Model =====")
print(baseline_model)


# ============================================================
# 5. Loss Function / Optimizer
# ============================================================
criterion = nn.CrossEntropyLoss()

baseline_optimizer = optim.SGD(
    baseline_model.parameters(),
    lr=0.01
)


# ============================================================
# 6. Training 설정
# ============================================================
epochs = 5


# ============================================================
# 7. Baseline Model Training
# ============================================================
print("\n===== Training Start =====")

for epoch in range(epochs):

    # Training Mode
    baseline_model.train()

    epoch_loss = 0.0

    for x_batch, y_batch in train_loader:

        # ----------------------------------------
        # 1. Gradient 초기화
        # ----------------------------------------
        baseline_optimizer.zero_grad()

        # ----------------------------------------
        # 2. Forward
        # ----------------------------------------
        output = baseline_model(x_batch)

        # ----------------------------------------
        # 3. Loss 계산
        # ----------------------------------------
        loss = criterion(
            output,
            y_batch
        )

        # ----------------------------------------
        # 4. Backpropagation
        # ----------------------------------------
        loss.backward()

        # ----------------------------------------
        # 5. Parameter Update
        # ----------------------------------------
        baseline_optimizer.step()

        # ----------------------------------------
        # Batch Loss 누적
        # ----------------------------------------
        epoch_loss += loss.item()

    # Epoch 평균 Loss
    avg_loss = (
        epoch_loss
        / len(train_loader)
    )

    print(
        f"Epoch [{epoch + 1}/{epochs}] "
        f"Loss: {avg_loss:.4f}"
    )


# ============================================================
# 8. Test Evaluation
# ============================================================
print("\n===== Test Evaluation =====")

baseline_model.eval()

correct = 0
total = 0

with torch.no_grad():

    for x_batch, y_batch in test_loader:

        # Forward
        output = baseline_model(x_batch)

        # 가장 큰 Logit의 Index
        prediction = torch.argmax(
            output,
            dim=1
        )

        # 맞은 Prediction 개수
        correct += (
            prediction == y_batch
        ).sum().item()

        # 전체 Sample 개수
        total += y_batch.size(0)


# ============================================================
# 9. Test Accuracy 계산
# ============================================================
baseline_test_accuracy = (
    correct
    / total
    * 100
)

print(
    f"Baseline Test Accuracy: "
    f"{baseline_test_accuracy:.2f}%"
)


# ============================================================
# 10. Train Accuracy도 계산
# ============================================================
print("\n===== Train Evaluation =====")

baseline_model.eval()

train_correct = 0
train_total = 0

with torch.no_grad():

    for x_batch, y_batch in train_loader:

        output = baseline_model(x_batch)

        prediction = torch.argmax(
            output,
            dim=1
        )

        train_correct += (
            prediction == y_batch
        ).sum().item()

        train_total += y_batch.size(0)


baseline_train_accuracy = (
    train_correct
    / train_total
    * 100
)

print(
    f"Baseline Train Accuracy: "
    f"{baseline_train_accuracy:.2f}%"
)


# ============================================================
# 11. Train / Test Accuracy 비교
# ============================================================
baseline_gap = (
    baseline_train_accuracy
    - baseline_test_accuracy
)

print("\n===== Baseline Result =====")

print(
    f"Train Accuracy : "
    f"{baseline_train_accuracy:.2f}%"
)

print(
    f"Test Accuracy  : "
    f"{baseline_test_accuracy:.2f}%"
)

print(
    f"Train/Test Gap : "
    f"{baseline_gap:.2f}%p"
)


# ============================================================
# 12. 다음 Dropout 실습을 위한 결과 저장
# ============================================================
baseline_accuracy = baseline_test_accuracy

print("\nBaseline Accuracy 저장 완료")
print(
    f"baseline_accuracy = "
    f"{baseline_accuracy:.2f}%"
)