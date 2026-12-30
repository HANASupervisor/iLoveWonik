# Mini 실습 — Hidden Size 변경

import torch
import torch.nn as nn
import torch.optim as optim

from torchvision import datasets, transforms
from torch.utils.data import DataLoader


# =========================================================
# 1. 기본 설정
# =========================================================

torch.manual_seed(42)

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
# 비교 실험에서 가능한 한 같은 순서로 데이터를
# 학습시키기 위해 매 실험마다 동일한 seed를 사용합니다.

def create_train_loader():

    generator = torch.Generator()
    generator.manual_seed(42)

    return DataLoader(
        train_dataset,
        batch_size=64,
        shuffle=True,
        generator=generator
    )


test_loader = DataLoader(
    test_dataset,
    batch_size=64,
    shuffle=False
)


# =========================================================
# 4. Model 생성 함수
# =========================================================

def create_model(hidden_size):

    model = nn.Sequential(

        # [Batch, 1, 28, 28]
        #        ↓
        # [Batch, 784]
        nn.Flatten(),

        # Input Layer → Hidden Layer
        nn.Linear(
            784,
            hidden_size
        ),

        nn.ReLU(),

        # Hidden Layer → Output Layer
        nn.Linear(
            hidden_size,
            10
        )
    )

    return model.to(device)


# =========================================================
# 5. Loss Function
# =========================================================

criterion = nn.CrossEntropyLoss()


# =========================================================
# 6. Training 함수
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

        # Training Mode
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

        loss_history.append(avg_loss)

        print(
            f"Epoch "
            f"{epoch + 1}/{epochs} "
            f"| Loss = {avg_loss:.4f}"
        )

    return loss_history


# =========================================================
# 7. Evaluation 함수
# =========================================================

def evaluate_model(
        model,
        test_loader
):

    # Evaluation Mode
    model.eval()

    correct = 0
    total = 0

    # 평가에서는 Gradient 계산 필요 없음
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

            # 맞은 개수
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
# 8. Baseline Model
#    Hidden Size = 128
# =========================================================

print()
print("=" * 60)
print("Baseline Model")
print("Hidden Size = 128")
print("=" * 60)

# Model 생성
torch.manual_seed(42)

baseline_model = create_model(
    hidden_size=128
)

print(baseline_model)


# Optimizer
baseline_optimizer = optim.SGD(
    baseline_model.parameters(),
    lr=0.01
)


# 새로운 Train Loader
baseline_train_loader = create_train_loader()


# Training
baseline_loss_history = train_model(
    baseline_model,
    baseline_train_loader,
    criterion,
    baseline_optimizer,
    epochs=5
)


# Evaluation
baseline_accuracy = evaluate_model(
    baseline_model,
    test_loader
)


print()
print(
    f"Baseline Final Loss     : "
    f"{baseline_loss_history[-1]:.4f}"
)

print(
    f"Baseline Test Accuracy : "
    f"{baseline_accuracy:.4f}"
)


# =========================================================
# 9. Hidden Size 변경 Model
#    128 → 256
# =========================================================

print()
print("=" * 60)
print("Experiment Model")
print("Hidden Size = 256")
print("=" * 60)

# 새 Model 생성
torch.manual_seed(42)

hidden_model = create_model(
    hidden_size=256
)

print(hidden_model)


# Learning Rate는 동일
hidden_optimizer = optim.SGD(
    hidden_model.parameters(),
    lr=0.01
)


# 같은 조건으로 DataLoader 재생성
hidden_train_loader = create_train_loader()


# Training
hidden_loss_history = train_model(
    hidden_model,
    hidden_train_loader,
    criterion,
    hidden_optimizer,
    epochs=5
)


# Evaluation
hidden_accuracy = evaluate_model(
    hidden_model,
    test_loader
)


print()
print(
    f"Hidden 256 Final Loss     : "
    f"{hidden_loss_history[-1]:.4f}"
)

print(
    f"Hidden 256 Test Accuracy : "
    f"{hidden_accuracy:.4f}"
)


# =========================================================
# 10. Baseline vs Hidden Size 256 비교
# =========================================================

print()
print("=" * 60)
print("실험 결과 비교")
print("=" * 60)

print(
    f"{'Model':<20}"
    f"{'Hidden':<10}"
    f"{'LR':<10}"
    f"{'Epoch':<10}"
    f"{'Loss':<12}"
    f"{'Accuracy'}"
)

print("-" * 75)

print(
    f"{'Baseline':<20}"
    f"{128:<10}"
    f"{0.01:<10}"
    f"{5:<10}"
    f"{baseline_loss_history[-1]:<12.4f}"
    f"{baseline_accuracy:.4f}"
)

print(
    f"{'Hidden 변경':<20}"
    f"{256:<10}"
    f"{0.01:<10}"
    f"{5:<10}"
    f"{hidden_loss_history[-1]:<12.4f}"
    f"{hidden_accuracy:.4f}"
)


# =========================================================
# 11. 결과 해석
# =========================================================

print()
print("=" * 60)
print("결과 해석")
print("=" * 60)

if hidden_accuracy > baseline_accuracy:

    print(
        "Hidden Size를 128 → 256으로 "
        "증가시켰을 때 Test Accuracy가 증가했습니다."
    )

elif hidden_accuracy < baseline_accuracy:

    print(
        "Hidden Size를 128 → 256으로 "
        "증가시켰지만 Test Accuracy는 감소했습니다."
    )

else:

    print(
        "Hidden Size를 증가시켰지만 "
        "Test Accuracy에는 큰 차이가 없습니다."
    )

print()
print(
    "※ Hidden Size가 커진다고 "
    "Accuracy가 항상 증가하는 것은 아닙니다."
)

# =========================================================
# 12. 확장 실습
#     Hidden Size = 64 / 128 / 256
# =========================================================

hidden_size_list = [
    64,
    128,
    256,
    512
]

results = []


for hidden_size in hidden_size_list:

    print()
    print("=" * 60)
    print(
        f"Hidden Size = {hidden_size}"
    )
    print("=" * 60)

    # -----------------------------------------------------
    # 매 실험마다 새로운 Model 생성
    # -----------------------------------------------------
    torch.manual_seed(42)

    model = create_model(
        hidden_size=hidden_size
    )

    # -----------------------------------------------------
    # Learning Rate 동일
    # -----------------------------------------------------
    optimizer = optim.SGD(
        model.parameters(),
        lr=0.01
    )

    # -----------------------------------------------------
    # 동일 조건 DataLoader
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
        epochs=5
    )

    # -----------------------------------------------------
    # Evaluation
    # -----------------------------------------------------
    accuracy = evaluate_model(
        model,
        test_loader
    )

    # -----------------------------------------------------
    # 결과 저장
    # -----------------------------------------------------
    results.append({
        "hidden_size": hidden_size,
        "loss": loss_history[-1],
        "accuracy": accuracy
    })


# =========================================================
# 결과표 출력
# =========================================================

print()
print("=" * 60)
print("Hidden Size 실험 결과")
print("=" * 60)

print(
    f"{'Hidden Size':<15}"
    f"{'Train Loss':<15}"
    f"{'Test Accuracy'}"
)

print("-" * 45)


for result in results:

    print(
        f"{result['hidden_size']:<15}"
        f"{result['loss']:<15.4f}"
        f"{result['accuracy']:.4f}"
    )