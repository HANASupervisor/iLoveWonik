#  Mini 실습 ③ — Epoch 변경

import copy

import torch
import torch.nn as nn
import torch.optim as optim

from torchvision import datasets, transforms
from torch.utils.data import DataLoader


# =========================================================
# 1. 기본 설정
# =========================================================

SEED = 42
BATCH_SIZE = 64
LEARNING_RATE = 0.01

torch.manual_seed(SEED)


# GPU / Apple Silicon / CPU 자동 선택
if torch.cuda.is_available():
    device = torch.device("cuda")

elif torch.backends.mps.is_available():
    device = torch.device("mps")

else:
    device = torch.device("cpu")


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


# =========================================================
# 3. DataLoader 생성 함수
# =========================================================
# Epoch 비교 실험에서 가능한 한 같은 조건을 유지하기 위해
# 동일한 Seed로 DataLoader를 생성합니다.
# =========================================================

def create_train_loader():

    generator = torch.Generator()
    generator.manual_seed(SEED)

    return DataLoader(
        train_dataset,
        batch_size=BATCH_SIZE,
        shuffle=True,
        generator=generator
    )


test_loader = DataLoader(
    test_dataset,
    batch_size=BATCH_SIZE,
    shuffle=False
)


# =========================================================
# 4. Model 생성 함수
# =========================================================
# Epoch만 변경하므로 Model 구조는 동일하게 유지
# =========================================================

def create_model():

    model = nn.Sequential(

        # [Batch, 1, 28, 28]
        #        ↓
        # [Batch, 784]
        nn.Flatten(),

        # Input → Hidden
        nn.Linear(
            784,
            128
        ),

        nn.ReLU(),

        # Hidden → Output
        nn.Linear(
            128,
            10
        )
    )

    return model


# =========================================================
# 5. 동일한 초기 Weight 준비
# =========================================================
# Epoch 5 Model과 Epoch 10 Model이
# 같은 출발점에서 학습하도록 초기 Weight를 저장
# =========================================================

torch.manual_seed(SEED)

initial_model = create_model()

initial_state = copy.deepcopy(
    initial_model.state_dict()
)


# =========================================================
# 6. Loss Function
# =========================================================

criterion = nn.CrossEntropyLoss()


# =========================================================
# 7. Training 함수
# =========================================================

def train_model(
        model,
        train_loader,
        criterion,
        optimizer,
        epochs
):

    loss_history = []

    for epoch in range(epochs):

        model.train()

        epoch_loss = 0.0


        for x_batch, y_batch in train_loader:

            # Device 이동
            x_batch = x_batch.to(device)
            y_batch = y_batch.to(device)


            # ---------------------------------------------
            # 1. Gradient 초기화
            # ---------------------------------------------

            optimizer.zero_grad()


            # ---------------------------------------------
            # 2. Forward
            # ---------------------------------------------

            output = model(x_batch)


            # ---------------------------------------------
            # 3. Loss 계산
            # ---------------------------------------------

            loss = criterion(
                output,
                y_batch
            )


            # ---------------------------------------------
            # 4. Backward
            # ---------------------------------------------

            loss.backward()


            # ---------------------------------------------
            # 5. Parameter Update
            # ---------------------------------------------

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
            f"Epoch "
            f"{epoch + 1}/{epochs}"
            f" | Loss = {avg_loss:.4f}"
        )


    return loss_history


# =========================================================
# 8. Evaluation 함수
# =========================================================

def evaluate_model(
        model,
        test_loader
):

    model.eval()

    correct = 0
    total = 0


    with torch.no_grad():

        for x_batch, y_batch in test_loader:

            x_batch = x_batch.to(device)
            y_batch = y_batch.to(device)


            # Forward
            output = model(x_batch)


            # 가장 큰 Logit의 Index = Prediction
            prediction = torch.argmax(
                output,
                dim=1
            )


            # 맞은 Sample 개수
            correct += (
                prediction == y_batch
            ).sum().item()


            # 전체 Sample 수
            total += y_batch.size(0)


    accuracy = (
        correct / total
    )


    return accuracy


# =========================================================
# 9. Epoch 실험 함수
# =========================================================

def run_experiment(
        epochs
):

    print()
    print("=" * 60)
    print(
        f"Epoch = {epochs}"
    )
    print("=" * 60)


    # -----------------------------------------------------
    # 새로운 Model 생성
    # -----------------------------------------------------

    model = create_model()


    # -----------------------------------------------------
    # 모든 Epoch 실험을 동일한 초기 Weight에서 시작
    # -----------------------------------------------------

    model.load_state_dict(
        initial_state
    )

    model = model.to(device)


    # -----------------------------------------------------
    # Optimizer
    # Learning Rate는 항상 0.01
    # -----------------------------------------------------

    optimizer = optim.SGD(
        model.parameters(),
        lr=LEARNING_RATE
    )


    # -----------------------------------------------------
    # 동일 조건의 Train Loader
    # -----------------------------------------------------

    train_loader = create_train_loader()


    # -----------------------------------------------------
    # Training
    # -----------------------------------------------------

    loss_history = train_model(
        model,
        train_loader,
        criterion,
        optimizer,
        epochs=epochs
    )


    # -----------------------------------------------------
    # Evaluation
    # -----------------------------------------------------

    accuracy = evaluate_model(
        model,
        test_loader
    )


    print()

    print(
        f"Final Train Loss : "
        f"{loss_history[-1]:.4f}"
    )

    print(
        f"Test Accuracy    : "
        f"{accuracy:.4f}"
    )


    return {
        "epochs": epochs,
        "loss_history": loss_history,
        "final_loss": loss_history[-1],
        "accuracy": accuracy
    }


# =========================================================
# 10. Baseline
#     Epoch = 5
# =========================================================

result_5 = run_experiment(
    epochs=5
)


# =========================================================
# 11. Epoch 변경
#     5 → 10
# =========================================================

result_10 = run_experiment(
    epochs=10
)


# =========================================================
# 12. Epoch 5 vs Epoch 10 결과 비교
# =========================================================

print()
print("=" * 70)
print("Epoch 실험 결과")
print("=" * 70)


print(
    f"{'Experiment':<18}"
    f"{'Hidden':<10}"
    f"{'LR':<10}"
    f"{'Epoch':<10}"
    f"{'Loss':<12}"
    f"{'Accuracy'}"
)


print("-" * 70)


print(
    f"{'Baseline':<18}"
    f"{128:<10}"
    f"{LEARNING_RATE:<10}"
    f"{5:<10}"
    f"{result_5['final_loss']:<12.4f}"
    f"{result_5['accuracy']:.4f}"
)


print(
    f"{'Epoch 변경':<18}"
    f"{128:<10}"
    f"{LEARNING_RATE:<10}"
    f"{10:<10}"
    f"{result_10['final_loss']:<12.4f}"
    f"{result_10['accuracy']:.4f}"
)


# =========================================================
# 13. 결과 해석
# =========================================================

print()
print("=" * 70)
print("결과 해석")
print("=" * 70)


if result_10["final_loss"] < result_5["final_loss"]:

    print(
        "Epoch를 5 → 10으로 증가시켰을 때 "
        "Final Train Loss가 감소했습니다."
    )

else:

    print(
        "Epoch를 증가시켰지만 "
        "Final Train Loss가 감소하지 않았습니다."
    )


if result_10["accuracy"] > result_5["accuracy"]:

    print(
        "Epoch를 5 → 10으로 증가시켰을 때 "
        "Test Accuracy도 증가했습니다."
    )

elif result_10["accuracy"] < result_5["accuracy"]:

    print(
        "Epoch를 증가시켰지만 "
        "Test Accuracy는 감소했습니다."
    )

else:

    print(
        "Epoch를 증가시켰지만 "
        "Test Accuracy에는 큰 차이가 없습니다."
    )


