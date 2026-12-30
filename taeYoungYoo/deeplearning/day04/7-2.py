# 개선 실험 ① — Baseline vs BatchNorm

import torch
import torch.nn as nn
import torch.optim as optim
import matplotlib.pyplot as plt

from torchvision import datasets, transforms
from torch.utils.data import DataLoader


# =========================================================
# 1. 실행 환경 설정
# =========================================================

torch.manual_seed(42)

device = torch.device(
    "mps" if torch.backends.mps.is_available()
    else "cuda" if torch.cuda.is_available()
    else "cpu"
)

print("Device:", device)


# =========================================================
# 2. MNIST Dataset 준비
# =========================================================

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
    batch_size=64,
    shuffle=True
)

test_loader = DataLoader(
    test_dataset,
    batch_size=64,
    shuffle=False
)

print("Train Dataset Size:", len(train_dataset))
print("Test Dataset Size :", len(test_dataset))


# =========================================================
# 3. Baseline Model
# =========================================================

class BaselineModel(nn.Module):

    def __init__(self):
        super().__init__()

        self.fc1 = nn.Linear(784, 128)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(128, 10)

    def forward(self, x):

        # [Batch, 1, 28, 28]
        #        ↓
        # [Batch, 784]

        x = x.view(x.size(0), -1)

        x = self.fc1(x)
        x = self.relu(x)
        x = self.fc2(x)

        return x


# =========================================================
# 4. BatchNorm Model
# =========================================================

class BatchNormModel(nn.Module):

    def __init__(self):
        super().__init__()

        self.fc1 = nn.Linear(784, 128)

        # Linear Output Feature = 128
        self.bn1 = nn.BatchNorm1d(128)

        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(128, 10)

    def forward(self, x):

        x = x.view(x.size(0), -1)

        x = self.fc1(x)

        # [Batch, 128]
        #        ↓
        # Batch Normalization
        #        ↓
        # [Batch, 128]

        x = self.bn1(x)

        x = self.relu(x)
        x = self.fc2(x)

        return x


# =========================================================
# 5. Model 생성
# =========================================================

baseline_model = BaselineModel().to(device)
batchnorm_model = BatchNormModel().to(device)

print("\n==============================")
print("Baseline Model")
print("==============================")
print(baseline_model)

print("\n==============================")
print("BatchNorm Model")
print("==============================")
print(batchnorm_model)


# =========================================================
# 6. 학습 함수
# =========================================================

def train_model(
    model,
    train_loader,
    epochs=10,
    learning_rate=0.001
):

    criterion = nn.CrossEntropyLoss()

    optimizer = optim.Adam(
        model.parameters(),
        lr=learning_rate
    )

    loss_history = []

    for epoch in range(epochs):

        # -------------------------------------------------
        # Training Mode
        # BatchNorm / Dropout 등에서 중요
        # -------------------------------------------------

        model.train()

        running_loss = 0.0

        for x_batch, y_batch in train_loader:

            x_batch = x_batch.to(device)
            y_batch = y_batch.to(device)

            # 1. Gradient 초기화
            optimizer.zero_grad()

            # 2. Forward
            outputs = model(x_batch)

            # 3. Loss 계산
            loss = criterion(
                outputs,
                y_batch
            )

            # 4. Backward
            loss.backward()

            # 5. Parameter Update
            optimizer.step()

            # Batch Loss 누적
            running_loss += loss.item()

        # Epoch 평균 Loss
        avg_loss = (
            running_loss
            / len(train_loader)
        )

        loss_history.append(avg_loss)

        print(
            f"Epoch [{epoch + 1:2d}/{epochs}] "
            f"Loss: {avg_loss:.4f}"
        )

    return loss_history


# =========================================================
# 7. 평가 함수
# =========================================================

def evaluate_model(
    model,
    test_loader
):

    # -----------------------------------------------------
    # Evaluation Mode
    #
    # BatchNorm:
    # Training 중 저장한
    # running mean / running variance 사용
    # -----------------------------------------------------

    model.eval()

    correct = 0
    total = 0

    with torch.no_grad():

        for x_batch, y_batch in test_loader:

            x_batch = x_batch.to(device)
            y_batch = y_batch.to(device)

            # Forward
            outputs = model(x_batch)

            # 가장 큰 Logit의 Index
            predicted = torch.argmax(
                outputs,
                dim=1
            )

            total += y_batch.size(0)

            correct += (
                predicted == y_batch
            ).sum().item()

    accuracy = (
        100.0 * correct / total
    )

    return accuracy


# =========================================================
# 8. Baseline Model 학습
# =========================================================

print("\n")
print("======================================")
print("Baseline Training")
print("======================================")

baseline_loss = train_model(
    baseline_model,
    train_loader,
    epochs=10,
    learning_rate=0.001
)


# =========================================================
# 9. BatchNorm Model 학습
# =========================================================

print("\n")
print("======================================")
print("BatchNorm Training")
print("======================================")

batchnorm_loss = train_model(
    batchnorm_model,
    train_loader,
    epochs=10,
    learning_rate=0.001
)


# =========================================================
# 10. Test Accuracy 평가
# =========================================================

baseline_accuracy = evaluate_model(
    baseline_model,
    test_loader
)

batchnorm_accuracy = evaluate_model(
    batchnorm_model,
    test_loader
)


# =========================================================
# 11. Test Accuracy 결과
# =========================================================

print("\n")
print("======================================")
print("Test Accuracy")
print("======================================")

print(
    f"Baseline Accuracy : "
    f"{baseline_accuracy:.2f}%"
)

print(
    f"BatchNorm Accuracy: "
    f"{batchnorm_accuracy:.2f}%"
)


# =========================================================
# 12. Final Training Loss 비교
# =========================================================

print("\n")
print("======================================")
print("Final Training Loss")
print("======================================")

print(
    f"Baseline Final Loss : "
    f"{baseline_loss[-1]:.4f}"
)

print(
    f"BatchNorm Final Loss: "
    f"{batchnorm_loss[-1]:.4f}"
)


# =========================================================
# 13. Epoch별 Loss 출력
# =========================================================

print("\n")
print("======================================")
print("Epoch Loss Comparison")
print("======================================")

print(
    f"{'Epoch':<8}"
    f"{'Baseline':<15}"
    f"{'BatchNorm':<15}"
)

print("-" * 38)

for epoch in range(len(baseline_loss)):

    print(
        f"{epoch + 1:<8}"
        f"{baseline_loss[epoch]:<15.4f}"
        f"{batchnorm_loss[epoch]:<15.4f}"
    )


# =========================================================
# 14. 최종 비교표
# =========================================================

print("\n")
print("======================================")
print("Final Comparison")
print("======================================")

print(
    f"{'Model':<15}"
    f"{'Final Loss':<15}"
    f"{'Test Accuracy':<15}"
)

print("-" * 45)

print(
    f"{'Baseline':<15}"
    f"{baseline_loss[-1]:<15.4f}"
    f"{baseline_accuracy:<15.2f}"
)

print(
    f"{'BatchNorm':<15}"
    f"{batchnorm_loss[-1]:<15.4f}"
    f"{batchnorm_accuracy:<15.2f}"
)


# =========================================================
# 15. Training Loss Curve
# =========================================================

epochs = range(
    1,
    len(baseline_loss) + 1
)

plt.figure(figsize=(8, 5))

plt.plot(
    epochs,
    baseline_loss,
    marker="o",
    label="Baseline"
)

plt.plot(
    epochs,
    batchnorm_loss,
    marker="o",
    label="BatchNorm"
)

plt.xlabel("Epoch")
plt.ylabel("Training Loss")

plt.title(
    "Baseline vs BatchNorm Training Loss"
)

plt.legend()
plt.grid()

plt.show()