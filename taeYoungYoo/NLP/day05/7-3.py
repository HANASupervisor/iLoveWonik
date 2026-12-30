# Mini 실습 ③ — 하나의 Batch Accuracy

# ============================================================
# Mini 실습 ③ — 하나의 Batch Accuracy
#
# 목표
#
# 학습된 Model
#      ↓
# Test DataLoader
#      ↓
# 하나의 Batch
#      ↓
# model.eval()
#      ↓
# torch.no_grad()
#      ↓
# Forward
#      ↓
# Logits [N, 10]
#      ↓
# argmax(dim=1)
#      ↓
# Prediction [N]
#      ↓
# Label [N] 비교
#      ↓
# Batch Accuracy
# ============================================================


# ------------------------------------------------------------
# Step 1. Library Import
# ------------------------------------------------------------

import torch
import torch.nn as nn

from torch.utils.data import DataLoader
from torchvision import datasets, transforms


# ------------------------------------------------------------
# Step 2. Random Seed 설정
# ------------------------------------------------------------

torch.manual_seed(0)


# ------------------------------------------------------------
# Step 3. Dataset 준비
# ------------------------------------------------------------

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


print("=" * 60)
print("Dataset")
print("=" * 60)

print("Train Dataset:", len(train_dataset))
print("Test Dataset :", len(test_dataset))


# ------------------------------------------------------------
# Step 4. DataLoader 준비
# ------------------------------------------------------------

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


print("\n" + "=" * 60)
print("DataLoader")
print("=" * 60)

print("Train Batches:", len(train_loader))
print("Test Batches :", len(test_loader))


# ------------------------------------------------------------
# Step 5. Model 만들기
# ------------------------------------------------------------
#
# Input
# [N, 1, 28, 28]
#
#       ↓ Flatten
#
# [N, 784]
#
#       ↓ Linear
#
# [N, 128]
#
#       ↓ ReLU
#
#       ↓ Linear
#
# Logits
# [N, 10]
# ------------------------------------------------------------

model = nn.Sequential(

    nn.Flatten(),

    nn.Linear(
        28 * 28,
        128
    ),

    nn.ReLU(),

    nn.Linear(
        128,
        10
    )
)


print("\n" + "=" * 60)
print("Model")
print("=" * 60)

print(model)


# ------------------------------------------------------------
# Step 6. Loss Function / Optimizer
# ------------------------------------------------------------

criterion = nn.CrossEntropyLoss()


optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.001
)


# ============================================================
# Step 7. 간단한 Model Training
# ============================================================
#
# 실습의 중심은 Accuracy이므로
# 간단하게 몇 Epoch만 학습한다.
# ============================================================

num_epochs = 3


print("\n" + "=" * 60)
print("Training Start")
print("=" * 60)


for epoch in range(num_epochs):

    # Training Mode
    model.train()

    total_loss = 0.0


    for x_batch, y_batch in train_loader:

        # 1. Gradient 초기화
        optimizer.zero_grad()

        # 2. Forward
        logits = model(x_batch)

        # 3. Loss
        loss = criterion(
            logits,
            y_batch
        )

        # 4. Backward
        loss.backward()

        # 5. Parameter Update
        optimizer.step()

        # Loss 누적
        total_loss += loss.item()


    epoch_loss = (
        total_loss
        / len(train_loader)
    )


    print(
        f"Epoch "
        f"{epoch + 1}/{num_epochs} | "
        f"Loss: {epoch_loss:.4f}"
    )


print("\nTraining Complete")

# ============================================================
# Step 8. Test DataLoader에서 하나의 Batch 가져오기
# ============================================================

x_batch, y_batch = next(iter(test_loader))


print("\n" + "=" * 60)
print("Step 8. Test Batch")
print("=" * 60)

print(
    "x_batch Shape:",
    x_batch.shape
)

print(
    "y_batch Shape:",
    y_batch.shape
)

# ============================================================
# Step 9. Evaluation Mode
# ============================================================

model.eval()

# ============================================================
# Step 10. Forward
# ============================================================

with torch.no_grad():

    logits = model(x_batch)


print("\n" + "=" * 60)
print("Step 10. Forward")
print("=" * 60)

print(
    "Input Shape :",
    x_batch.shape
)

print(
    "Logits Shape:",
    logits.shape
)

# ============================================================
# Step 11. Logits 확인
# ============================================================

print("\n" + "=" * 60)
print("Step 11. 첫 번째 Sample Logits")
print("=" * 60)

print(logits[0])

# ============================================================
# Step 12. Prediction 만들기
# ============================================================

pred = torch.argmax(
    logits,
    dim=1
)


print("\n" + "=" * 60)
print("Step 12. Prediction")
print("=" * 60)

print(
    "Logits Shape     :",
    logits.shape
)

print(
    "Prediction Shape :",
    pred.shape
)

# ============================================================
# Step 13. Prediction / Label 확인
# ============================================================

print("\n" + "=" * 60)
print("Step 13. Prediction vs Label")
print("=" * 60)

print(
    "Prediction:",
    pred[:10]
)

print(
    "Label     :",
    y_batch[:10]
)

# ============================================================
# Step 14. Prediction과 Label 비교
# ============================================================

correct = (
    pred == y_batch
)


print("\n" + "=" * 60)
print("Step 14. Correct")
print("=" * 60)

print(
    "Correct:",
    correct[:10]
)

# ============================================================
# Step 15. 맞은 개수
# ============================================================

correct_count = (
    correct.sum().item()
)


print("\n" + "=" * 60)
print("Step 15. Correct Count")
print("=" * 60)

print(
    "맞은 개수:",
    correct_count
)

# ============================================================
# Step 16. Batch Size
# ============================================================

batch_size = y_batch.size(0)


print(
    "전체 개수:",
    batch_size
)

# ============================================================
# Step 17. Batch Accuracy
# ============================================================

batch_acc = (
    correct_count
    / batch_size
)


print("\n" + "=" * 60)
print("Step 17. Batch Accuracy")
print("=" * 60)

print(
    "맞은 개수:",
    correct_count
)

print(
    "전체 개수:",
    batch_size
)

print(
    f"Accuracy: "
    f"{batch_acc:.4f}"
)

print(
    f"Accuracy: "
    f"{batch_acc * 100:.2f}%"
)

# ============================================================
# Step 18. 틀린 Prediction 찾기
# ============================================================

wrong = (
    pred != y_batch
)


print("\n" + "=" * 60)
print("Step 18. Wrong Prediction")
print("=" * 60)

print(
    "틀린 Prediction:",
    pred[wrong]
)

print(
    "실제 Label:",
    y_batch[wrong]
)