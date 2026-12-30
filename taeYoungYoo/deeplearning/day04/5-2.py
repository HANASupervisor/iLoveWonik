# Mini 실습 ② — Learning Rate 변경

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
EPOCHS = 5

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
# 실험마다 같은 순서로 Shuffle되도록
# Generator의 Seed를 동일하게 설정합니다.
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
# Learning Rate만 비교하므로
# Model 구조는 모든 실험에서 동일합니다.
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
# 5. 모든 실험에서 사용할 동일한 초기 Weight 준비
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
        epochs=5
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
            # 3. Loss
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


            # 가장 큰 Logit의 Index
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
# 9. 하나의 Learning Rate 실험 함수
# =========================================================

def run_experiment(
        learning_rate
):

    print()
    print("=" * 60)
    print(
        f"Learning Rate = {learning_rate}"
    )
    print("=" * 60)


    # -----------------------------------------------------
    # 새로운 Model 생성
    # -----------------------------------------------------

    model = create_model()


    # -----------------------------------------------------
    # 모든 실험을 동일한 초기 Weight에서 시작
    # -----------------------------------------------------

    model.load_state_dict(
        initial_state
    )

    model = model.to(device)


    # -----------------------------------------------------
    # Learning Rate만 변경
    # -----------------------------------------------------

    optimizer = optim.SGD(
        model.parameters(),
        lr=learning_rate
    )


    # -----------------------------------------------------
    # 같은 조건의 DataLoader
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
        epochs=EPOCHS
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
        "learning_rate": learning_rate,
        "loss_history": loss_history,
        "final_loss": loss_history[-1],
        "accuracy": accuracy
    }


# =========================================================
# 10. Baseline
#     Learning Rate = 0.01
# =========================================================

baseline_result = run_experiment(
    learning_rate=0.01
)


# =========================================================
# 11. Learning Rate 변경
#     0.01 → 0.001
# =========================================================

lr_result = run_experiment(
    learning_rate=0.001
)


# =========================================================
# 12. Baseline vs Learning Rate 변경 결과
# =========================================================

print()
print("=" * 70)
print("Learning Rate 실험 결과")
print("=" * 70)


print(
    f"{'Experiment':<18}"
    f"{'Hidden':<10}"
    f"{'LR':<12}"
    f"{'Epoch':<10}"
    f"{'Loss':<12}"
    f"{'Accuracy'}"
)


print("-" * 70)


print(
    f"{'Baseline':<18}"
    f"{128:<10}"
    f"{0.01:<12}"
    f"{EPOCHS:<10}"
    f"{baseline_result['final_loss']:<12.4f}"
    f"{baseline_result['accuracy']:.4f}"
)


print(
    f"{'LR 변경':<18}"
    f"{128:<10}"
    f"{0.001:<12}"
    f"{EPOCHS:<10}"
    f"{lr_result['final_loss']:<12.4f}"
    f"{lr_result['accuracy']:.4f}"
)


# =========================================================
# 13. 결과 해석
# =========================================================

print()
print("=" * 70)
print("결과 해석")
print("=" * 70)


if lr_result["accuracy"] > baseline_result["accuracy"]:

    print(
        "Learning Rate를 0.01 → 0.001로 줄였을 때 "
        "Test Accuracy가 증가했습니다."
    )


elif lr_result["accuracy"] < baseline_result["accuracy"]:

    print(
        "Learning Rate를 0.01 → 0.001로 줄였을 때 "
        "Test Accuracy가 감소했습니다."
    )


else:

    print(
        "Learning Rate를 변경했지만 "
        "Test Accuracy에는 큰 차이가 없습니다."
    )


print()
