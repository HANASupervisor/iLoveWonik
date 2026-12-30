# Mini 실습 ③ — Epoch 수 변경하기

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
HIDDEN_SIZE = 128
LEARNING_RATE = 0.001

# 이번 실습에서 변경할 Epoch
EPOCH_LIST = [
    10,
    50,
    100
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
#
# MNIST Image
# [Batch, 1, 28, 28]
#          ↓
#       Flatten
#          ↓
# [Batch, 784]
#          ↓
# Linear(784 → 128)
#          ↓
#        ReLU
#          ↓
# Linear(128 → 10)
#          ↓
# [Batch, 10]
# =========================================================

class Net(nn.Module):

    def __init__(self):

        super().__init__()

        # Input Layer → Hidden Layer
        self.fc1 = nn.Linear(
            28 * 28,
            HIDDEN_SIZE
        )

        # Activation Function
        self.relu = nn.ReLU()

        # Hidden Layer → Output Layer
        self.fc2 = nn.Linear(
            HIDDEN_SIZE,
            10
        )


    def forward(self, x):

        # -------------------------------------------------
        # Input Shape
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


    # -----------------------------------------------------
    # Evaluation에서는 Gradient 계산 필요 없음
    # -----------------------------------------------------

    with torch.no_grad():

        for x, y in test_loader:

            # Forward
            output = model(x)

            # output.shape
            # [Batch, 10]

            # -------------------------------------------------
            # 가장 큰 Logit의 Index를 Prediction으로 선택
            # -------------------------------------------------

            predicted = torch.argmax(
                output,
                dim=1
            )

            # predicted.shape
            # [Batch]

            total += y.size(0)

            correct += (
                predicted == y
            ).sum().item()


    accuracy = correct / total

    return accuracy


# =========================================================
# 6. 특정 Epoch만큼 학습하는 함수
# =========================================================

def train_model(epochs):

    # -----------------------------------------------------
    # 모든 실험을 동일한 Seed에서 시작
    # -----------------------------------------------------

    torch.manual_seed(SEED)


    # -----------------------------------------------------
    # 새로운 Model 생성
    #
    # Epoch 실험마다 반드시 새로운 Model에서 시작
    # -----------------------------------------------------

    model = Net()


    # -----------------------------------------------------
    # Loss Function
    # -----------------------------------------------------

    criterion = nn.CrossEntropyLoss()


    # -----------------------------------------------------
    # Optimizer
    #
    # 모든 실험에서 동일
    # Adam / lr = 0.001
    # -----------------------------------------------------

    optimizer = optim.Adam(
        model.parameters(),
        lr=LEARNING_RATE
    )


    # -----------------------------------------------------
    # Epoch별 평균 Loss 저장
    # -----------------------------------------------------

    loss_history = []


    print()
    print("=" * 65)

    print(
        f"Epoch Experiment = {epochs}"
    )

    print(
        "Model Structure  = "
        "784 → 128 → 10"
    )

    print(
        f"Batch Size       = "
        f"{BATCH_SIZE}"
    )

    print(
        f"Learning Rate    = "
        f"{LEARNING_RATE}"
    )

    print(
        "Optimizer        = Adam"
    )

    print("=" * 65)


    # =====================================================
    # 7. Epoch Loop
    # =====================================================

    for epoch in range(epochs):

        # Training Mode
        model.train()

        total_loss = 0.0


        # =================================================
        # 8. Batch Loop
        # =================================================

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
            # =============================================

            optimizer.step()


            # =============================================
            # Batch Loss 누적
            # =============================================

            total_loss += loss.item()


        # =================================================
        # 9. Epoch 평균 Loss 계산
        # =================================================

        avg_loss = (
            total_loss /
            len(train_loader)
        )


        # Epoch별 Loss 저장
        loss_history.append(
            avg_loss
        )


        # -------------------------------------------------
        # 현재 Epoch 결과 출력
        # -------------------------------------------------

        print(
            f"Epoch "
            f"[{epoch + 1:3d}/{epochs}] "
            f"Loss: {avg_loss:.4f}"
        )


    # =====================================================
    # 10. Test Dataset Evaluation
    # =====================================================

    accuracy = evaluate(
        model
    )


    print("-" * 65)

    print(
        f"Final Training Loss : "
        f"{loss_history[-1]:.4f}"
    )

    print(
        f"Test Accuracy       : "
        f"{accuracy * 100:.2f}%"
    )


    # -----------------------------------------------------
    # 결과 반환
    # -----------------------------------------------------

    return {
        "epochs": epochs,
        "loss_history": loss_history,
        "final_loss": loss_history[-1],
        "accuracy": accuracy
    }


# =========================================================
# 11. Main
# =========================================================

if __name__ == "__main__":

    print()
    print("=" * 75)

    print(
        "MNIST Epoch Experiment"
    )

    print("=" * 75)

    print(
        "Model Structure : "
        "784 → 128 → 10"
    )

    print(
        f"Batch Size      : "
        f"{BATCH_SIZE}"
    )

    print(
        f"Hidden Size     : "
        f"{HIDDEN_SIZE}"
    )

    print(
        f"Learning Rate   : "
        f"{LEARNING_RATE}"
    )

    print(
        "Optimizer       : Adam"
    )

    print(
        f"Epoch List      : "
        f"{EPOCH_LIST}"
    )


    # =====================================================
    # 12. 실험 결과 저장
    # =====================================================

    results = {}


    # =====================================================
    # 13. Epoch 변경 실험
    # =====================================================

    for epochs in EPOCH_LIST:

        result = train_model(
            epochs
        )

        results[epochs] = result


    # =====================================================
    # 14. 최종 결과 비교
    # =====================================================

    print()
    print("=" * 75)
    print("최종 실험 결과")
    print("=" * 75)

    print(
        f"{'Epoch':<15}"
        f"{'Final Loss':<20}"
        f"{'Test Accuracy':<20}"
    )

    print("-" * 75)


    for epochs in EPOCH_LIST:

        result = results[
            epochs
        ]

        print(
            f"{epochs:<15}"
            f"{result['final_loss']:<20.4f}"
            f"{result['accuracy'] * 100:<20.2f}%"
        )


    # =====================================================
    # 15. 가장 높은 Test Accuracy 확인
    # =====================================================

    best_epoch = max(
        results,
        key=lambda epoch:
            results[epoch]["accuracy"]
    )

    best_result = results[
        best_epoch
    ]


    print()
    print("=" * 75)
    print("가장 높은 Test Accuracy")
    print("=" * 75)

    print(
        f"Epoch         : "
        f"{best_epoch}"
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
    # 16. Loss Curve 비교
    # =====================================================

    plt.figure(
        figsize=(10, 6)
    )


    for epochs in EPOCH_LIST:

        loss_history = (
            results[epochs][
                "loss_history"
            ]
        )

        epochs_range = range(
            1,
            len(loss_history) + 1
        )

        plt.plot(
            epochs_range,
            loss_history,
            label=f"Epoch={epochs}"
        )


    plt.xlabel(
        "Epoch"
    )

    plt.ylabel(
        "Training Loss"
    )

    plt.title(
        "Epoch vs Training Loss"
    )

    plt.legend()

    plt.grid()

    plt.tight_layout()

    plt.show()


    # =====================================================
    # 17. 최종 정리
    # =====================================================

    print()
    print("=" * 75)

    print(
        "Epoch 변경 "
        "→ Training 반복 횟수 변화 "
        "→ Training Loss 변화 "
        "→ Test Accuracy 비교"
    )

    print("=" * 75)