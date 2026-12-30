# Mini 실습 확장 — Dropout Rate 바꾸기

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
# 4. Dropout Rate를 받을 수 있는 Model 정의
# ============================================================
class DropoutDNN(nn.Module):

    def __init__(self, dropout_p):
        super().__init__()

        self.model = nn.Sequential(
            nn.Flatten(),
            nn.Linear(784, 128),
            nn.ReLU(),
            nn.Dropout(p=dropout_p),
            nn.Linear(128, 10)
        )

    def forward(self, x):
        return self.model(x)


# ============================================================
# 5. Training 함수
# ============================================================
def train_model(
    model,
    train_loader,
    epochs=5,
    learning_rate=0.01
):

    criterion = nn.CrossEntropyLoss()

    optimizer = optim.SGD(
        model.parameters(),
        lr=learning_rate
    )

    print("\n===== Training Start =====")

    for epoch in range(epochs):

        # Training Mode
        # Dropout ON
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
            output = model(x_batch)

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
            optimizer.step()

            # ----------------------------------------
            # Batch Loss 누적
            # ----------------------------------------
            epoch_loss += loss.item()

        avg_loss = (
            epoch_loss
            / len(train_loader)
        )

        print(
            f"Epoch [{epoch + 1}/{epochs}] "
            f"Loss: {avg_loss:.4f}"
        )


# ============================================================
# 6. Accuracy 계산 함수
# ============================================================
def evaluate_model(
    model,
    data_loader
):

    # Evaluation Mode
    # Dropout OFF
    model.eval()

    correct = 0
    total = 0

    with torch.no_grad():

        for x_batch, y_batch in data_loader:

            # Forward
            output = model(x_batch)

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

    accuracy = (
        correct
        / total
        * 100
    )

    return accuracy


# ============================================================
# 7. 하나의 Dropout Rate 실험 함수
# ============================================================
def run_experiment(
    dropout_p,
    train_loader,
    test_loader,
    epochs=5,
    learning_rate=0.01
):

    print("\n")
    print("=" * 60)
    print(
        f"Dropout Experiment "
        f"p = {dropout_p}"
    )
    print("=" * 60)

    # --------------------------------------------------------
    # 동일한 초기 조건을 위한 Seed 재설정
    # --------------------------------------------------------
    torch.manual_seed(42)

    # --------------------------------------------------------
    # Model 생성
    # --------------------------------------------------------
    model = DropoutDNN(
        dropout_p=dropout_p
    )

    print("\nModel Structure")
    print(model)

    # --------------------------------------------------------
    # Training
    # --------------------------------------------------------
    train_model(
        model=model,
        train_loader=train_loader,
        epochs=epochs,
        learning_rate=learning_rate
    )

    # --------------------------------------------------------
    # Train Accuracy
    # --------------------------------------------------------
    train_accuracy = evaluate_model(
        model,
        train_loader
    )

    # --------------------------------------------------------
    # Test Accuracy
    # --------------------------------------------------------
    test_accuracy = evaluate_model(
        model,
        test_loader
    )

    # --------------------------------------------------------
    # Train / Test Gap
    # --------------------------------------------------------
    gap = (
        train_accuracy
        - test_accuracy
    )

    print("\n===== Result =====")

    print(
        f"Dropout Rate  : "
        f"{dropout_p}"
    )

    print(
        f"Train Accuracy: "
        f"{train_accuracy:.2f}%"
    )

    print(
        f"Test Accuracy : "
        f"{test_accuracy:.2f}%"
    )

    print(
        f"Train/Test Gap: "
        f"{gap:.2f}%p"
    )

    return {
        "dropout_p": dropout_p,
        "train_accuracy": train_accuracy,
        "test_accuracy": test_accuracy,
        "gap": gap
    }


# ============================================================
# 8. 공통 실험 조건
# ============================================================
epochs = 5
learning_rate = 0.01

dropout_rates = [
    0.0,
    0.2,
    0.3,
    0.5,
    0.6,
    0.8
]


# ============================================================
# 9. Dropout Rate별 실험
# ============================================================
results = []

for dropout_p in dropout_rates:

    result = run_experiment(
        dropout_p=dropout_p,
        train_loader=train_loader,
        test_loader=test_loader,
        epochs=epochs,
        learning_rate=learning_rate
    )

    results.append(result)


# ============================================================
# 10. 전체 결과 비교
# ============================================================
print("\n")
print("=" * 70)
print("Dropout Rate Comparison")
print("=" * 70)

print(
    f"{'Dropout':<12}"
    f"{'Train Acc':<15}"
    f"{'Test Acc':<15}"
    f"{'Gap':<15}"
)

print("-" * 70)

for result in results:

    print(
        f"{result['dropout_p']:<12.1f}"
        f"{result['train_accuracy']:<15.2f}"
        f"{result['test_accuracy']:<15.2f}"
        f"{result['gap']:<15.2f}"
    )


# ============================================================
# 11. Test Accuracy가 가장 높은 결과 찾기
# ============================================================
best_result = max(
    results,
    key=lambda x: x["test_accuracy"]
)

print("\n===== Best Test Accuracy =====")

print(
    f"Best Dropout Rate : "
    f"{best_result['dropout_p']}"
)

print(
    f"Train Accuracy    : "
    f"{best_result['train_accuracy']:.2f}%"
)

print(
    f"Test Accuracy     : "
    f"{best_result['test_accuracy']:.2f}%"
)

print(
    f"Train/Test Gap    : "
    f"{best_result['gap']:.2f}%p"
)
