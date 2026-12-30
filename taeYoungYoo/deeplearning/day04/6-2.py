#  Mini 실습: Dropout Model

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
# 4. Dropout Model 정의
#    Baseline과 동일한 구조에서 Dropout만 추가
# ============================================================
dropout_model = nn.Sequential(
    nn.Flatten(),
    nn.Linear(784, 128),
    nn.ReLU(),
    nn.Dropout(p=0.5),
    nn.Linear(128, 10)
)

print("===== Dropout Model =====")
print(dropout_model)


# ============================================================
# 5. Loss Function / Optimizer
# ============================================================
criterion = nn.CrossEntropyLoss()

dropout_optimizer = optim.SGD(
    dropout_model.parameters(),
    lr=0.01
)


# ============================================================
# 6. Training 설정
# ============================================================
epochs = 5


# ============================================================
# 7. Dropout Model Training
# ============================================================
print("\n===== Dropout Training Start =====")

for epoch in range(epochs):

    # Training Mode
    # Dropout ON
    dropout_model.train()

    epoch_loss = 0.0

    for x_batch, y_batch in train_loader:

        # ----------------------------------------
        # 1. Gradient 초기화
        # ----------------------------------------
        dropout_optimizer.zero_grad()

        # ----------------------------------------
        # 2. Forward
        #    Dropout이 활성화된 상태
        # ----------------------------------------
        output = dropout_model(x_batch)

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
        dropout_optimizer.step()

        # Batch Loss 누적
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
# 8. Training 중 Dropout 동작 확인
# ============================================================
print("\n===== Dropout Training Mode 확인 =====")

dropout_model.train()

x_batch, y_batch = next(
    iter(train_loader)
)

output1 = dropout_model(x_batch)
output2 = dropout_model(x_batch)

print("\n첫 번째 Forward 결과")
print(output1[0])

print("\n두 번째 Forward 결과")
print(output2[0])

print(
    "\nTraining Mode에서는 같은 Input이어도 "
    "Dropout 때문에 Output이 달라질 수 있습니다."
)


# ============================================================
# 9. Evaluation Mode에서 Dropout 동작 확인
# ============================================================
print("\n===== Dropout Evaluation Mode 확인 =====")

dropout_model.eval()

with torch.no_grad():

    eval_output1 = dropout_model(x_batch)
    eval_output2 = dropout_model(x_batch)

print("\n첫 번째 Evaluation Output")
print(eval_output1[0])

print("\n두 번째 Evaluation Output")
print(eval_output2[0])

print(
    "\nEvaluation Mode에서는 Dropout이 비활성화됩니다."
)


# ============================================================
# 10. Test Accuracy 계산
# ============================================================
print("\n===== Test Evaluation =====")

dropout_model.eval()

correct = 0
total = 0

with torch.no_grad():

    for x_batch, y_batch in test_loader:

        # Forward
        output = dropout_model(x_batch)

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


dropout_test_accuracy = (
    correct
    / total
    * 100
)

print(
    f"Dropout Test Accuracy: "
    f"{dropout_test_accuracy:.2f}%"
)


# ============================================================
# 11. Train Accuracy 계산
# ============================================================
print("\n===== Train Evaluation =====")

# Train Accuracy를 계산할 때도
# Evaluation Mode에서 측정
dropout_model.eval()

train_correct = 0
train_total = 0

with torch.no_grad():

    for x_batch, y_batch in train_loader:

        output = dropout_model(x_batch)

        prediction = torch.argmax(
            output,
            dim=1
        )

        train_correct += (
            prediction == y_batch
        ).sum().item()

        train_total += y_batch.size(0)


dropout_train_accuracy = (
    train_correct
    / train_total
    * 100
)

print(
    f"Dropout Train Accuracy: "
    f"{dropout_train_accuracy:.2f}%"
)


# ============================================================
# 12. Train / Test Gap 계산
# ============================================================
dropout_gap = (
    dropout_train_accuracy
    - dropout_test_accuracy
)

print("\n===== Dropout Result =====")

print(
    f"Train Accuracy : "
    f"{dropout_train_accuracy:.2f}%"
)

print(
    f"Test Accuracy  : "
    f"{dropout_test_accuracy:.2f}%"
)

print(
    f"Train/Test Gap : "
    f"{dropout_gap:.2f}%p"
)


# ============================================================
# 13. 결과 저장
# ============================================================
dropout_accuracy = dropout_test_accuracy

print("\nDropout Accuracy 저장 완료")

print(
    f"dropout_accuracy = "
    f"{dropout_accuracy:.2f}%"
)