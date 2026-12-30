# Mini 실습 ② — Learning Rate 변경하기

import torch
import torch.nn as nn
import torch.optim as optim
import matplotlib.pyplot as plt

from torchvision import datasets, transforms
from torch.utils.data import DataLoader


# =========================================================
# 1. 실험 환경 설정
# =========================================================

SEED = 42

BATCH_SIZE = 64
EPOCHS = 5

# 이번 실습에서 비교할 Learning Rate
LEARNING_RATES = [
    0.0001,
    0.001,
    0.01,
    0.1
]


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


# =========================================================
# 3. DataLoader 준비
# =========================================================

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


# =========================================================
# 4. DNN Model 정의
# =========================================================

class Net(nn.Module):

    def __init__(self):

        super().__init__()

        # Input → Hidden
        self.fc1 = nn.Linear(
            28 * 28,
            128
        )

        # Activation Function
        self.relu = nn.ReLU()

        # Hidden → Output
        self.fc2 = nn.Linear(
            128,
            10
        )


    def forward(self, x):

        # -------------------------------------------------
        # Input
        # [Batch, 1, 28, 28]
        # -------------------------------------------------

        # Flatten
        x = x.view(
            x.size(0),
            -1
        )

        # [Batch, 784]

        x = self.fc1(x)

        # [Batch, 128]

        x = self.relu(x)

        # [Batch, 128]

        x = self.fc2(x)

        # [Batch, 10]

        return x


# =========================================================
# 5. Test Accuracy 계산 함수
# =========================================================

def evaluate(model):

    # Evaluation Mode
    model.eval()

    correct = 0
    total = 0

    # Evaluation에서는 Gradient 계산 필요 없음
    with torch.no_grad():

        for x, y in test_loader:

            # Forward
            output = model(x)

            # output
            # [Batch, 10]

            # 가장 큰 Logit의 Index
            predicted = torch.argmax(
                output,
                dim=1
            )

            # predicted
            # [Batch]

            total += y.size(0)

            correct += (
                predicted == y
            ).sum().item()

    accuracy = correct / total

    return accuracy


# =========================================================
# 6. 하나의 Learning Rate로 학습하는 함수
# =========================================================

def train_model(lr):

    # -----------------------------------------------------
    # 매 실험을 동일한 초기 조건에서 시작
    # -----------------------------------------------------

    torch.manual_seed(SEED)

    # -----------------------------------------------------
    # 새로운 Model 생성
    #
    # Learning Rate 실험마다 반드시
    # 새로운 모델에서 시작
    # -----------------------------------------------------

    model = Net()

    # -----------------------------------------------------
    # Loss Function
    # -----------------------------------------------------

    criterion = nn.CrossEntropyLoss()

    # -----------------------------------------------------
    # Optimizer
    #
    # 이번 실습에서 변경하는 부분
    # lr = Learning Rate
    # -----------------------------------------------------

    optimizer = optim.Adam(
        model.parameters(),
        lr=lr
    )

    # Epoch별 평균 Loss 저장
    loss_history = []

    print()
    print("=" * 60)

    print(
        f"Learning Rate = {lr}"
    )

    print(
        "Model Structure = "
        "784 → 128 → 10"
    )

    print(
        f"Batch Size = {BATCH_SIZE}"
    )

    print(
        f"Epochs = {EPOCHS}"
    )

    print("=" * 60)


    # =====================================================
    # 7. Training Loop
    # =====================================================

    for epoch in range(EPOCHS):

        # Training Mode
        model.train()

        total_loss = 0.0


        # -------------------------------------------------
        # Batch Loop
        # -------------------------------------------------

        for x, y in train_loader:

            # =============================================
            # Step 1
            # Gradient 초기화
            # =============================================

            optimizer.zero_grad()


            # =============================================
            # Step 2
            # Forward
            # =============================================

            output = model(x)


            # =============================================
            # Step 3
            # Loss 계산
            # =============================================

            loss = criterion(
                output,
                y
            )


            # =============================================
            # Step 4
            # Backward
            #
            # Gradient 계산
            # =============================================

            loss.backward()


            # =============================================
            # Step 5
            # Parameter Update
            #
            # 여기서 Learning Rate가 사용됨
            # =============================================

            optimizer.step()


            # Batch Loss 누적
            total_loss += loss.item()


        # -------------------------------------------------
        # Epoch 평균 Loss
        # -------------------------------------------------

        avg_loss = (
            total_loss /
            len(train_loader)
        )


        # Loss 기록
        loss_history.append(
            avg_loss
        )


        print(
            f"Epoch "
            f"[{epoch + 1}/{EPOCHS}] "
            f"Loss: {avg_loss:.4f}"
        )


    # =====================================================
    # 8. Test Dataset Evaluation
    # =====================================================

    accuracy = evaluate(
        model
    )


    print(
        f"Test Accuracy: "
        f"{accuracy * 100:.2f}%"
    )


    # -----------------------------------------------------
    # 결과 반환
    # -----------------------------------------------------

    return {
        "learning_rate": lr,
        "loss_history": loss_history,
        "final_loss": loss_history[-1],
        "accuracy": accuracy
    }


# =========================================================
# 9. Main
# =========================================================

if __name__ == "__main__":

    print()
    print("=" * 70)

    print(
        "MNIST Learning Rate Experiment"
    )

    print("=" * 70)

    print(
        "Model Structure : "
        "784 → 128 → 10"
    )

    print(
        f"Batch Size      : "
        f"{BATCH_SIZE}"
    )

    print(
        f"Epochs          : "
        f"{EPOCHS}"
    )

    print(
        f"Learning Rates  : "
        f"{LEARNING_RATES}"
    )


    # =====================================================
    # 10. 실험 결과 저장
    # =====================================================

    results = {}


    # =====================================================
    # 11. Learning Rate 변경 실험
    # =====================================================

    for lr in LEARNING_RATES:

        result = train_model(
            lr
        )

        results[lr] = result


    # =====================================================
    # 12. 최종 결과 비교
    # =====================================================

    print()
    print("=" * 75)
    print("최종 실험 결과")
    print("=" * 75)

    print(
        f"{'Learning Rate':<18}"
        f"{'Final Loss':<18}"
        f"{'Test Accuracy':<18}"
    )

    print("-" * 75)


    for lr in LEARNING_RATES:

        result = results[lr]

        print(
            f"{lr:<18}"
            f"{result['final_loss']:<18.4f}"
            f"{result['accuracy'] * 100:<18.2f}%"
        )


    # =====================================================
    # 13. 가장 높은 Test Accuracy 확인
    # =====================================================

    best_lr = max(
        results,
        key=lambda lr: results[lr]["accuracy"]
    )

    best_result = results[
        best_lr
    ]


    print()
    print("=" * 75)
    print("가장 높은 Test Accuracy")
    print("=" * 75)

    print(
        f"Learning Rate : "
        f"{best_lr}"
    )

    print(
        f"Final Loss    : "
        f"{best_result['final_loss']:.4f}"
    )

    print(
        f"Test Accuracy : "
        f"{best_result['accuracy'] * 100:.2f}%"
    )


    # =====================================================
    # 14. Loss Curve 비교
    # =====================================================

    plt.figure(
        figsize=(9, 6)
    )


    for lr in LEARNING_RATES:

        loss_history = (
            results[lr]["loss_history"]
        )

        epochs_range = range(
            1,
            len(loss_history) + 1
        )

        plt.plot(
            epochs_range,
            loss_history,
            marker="o",
            label=f"lr={lr}"
        )


    plt.xlabel(
        "Epoch"
    )

    plt.ylabel(
        "Average Loss"
    )

    plt.title(
        "Learning Rate vs Training Loss"
    )

    plt.legend()

    plt.grid()

    plt.tight_layout()

    plt.show()


    # =====================================================
    # 15. 최종 정리
    # =====================================================

    print()
    print("=" * 75)

    print(
        "Learning Rate 변경 "
        "→ Weight Update 크기 변화 "
        "→ Loss 변화 "
        "→ Test Accuracy 비교"
    )

    print("=" * 75)