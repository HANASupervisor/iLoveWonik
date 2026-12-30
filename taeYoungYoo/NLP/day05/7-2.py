# Mini 실습 ② — Epoch Training

# ============================================================
# Mini 실습 ② — Epoch Training
#
# 목표
# 하나의 Batch Training Step을
# 모든 Batch에 반복하고,
# 이를 여러 Epoch 동안 반복한다.
#
# Training Data
#      ↓
# DataLoader
#      ↓
# Epoch Loop
#      ↓
# Batch Loop
#      ↓
# zero_grad
#      ↓
# Forward
#      ↓
# Loss
#      ↓
# Backward
#      ↓
# optimizer.step
#      ↓
# Epoch Loss 계산
# ============================================================


# ------------------------------------------------------------
# Step 1. Library Import
# ------------------------------------------------------------

import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader
import matplotlib.pyplot as plt


# ------------------------------------------------------------
# Step 2. Random Seed 설정
# ------------------------------------------------------------

torch.manual_seed(0)


# ------------------------------------------------------------
# Step 3. Training Data 준비
# ------------------------------------------------------------
#
# 목표 관계
#
# y = 2x + 1
#
# Model이 학습해야 할 값
#
# Weight → 2
# Bias   → 1
# ------------------------------------------------------------

x = torch.linspace(
    0,
    10,
    100
).unsqueeze(1)

y = 2 * x + 1


print("=" * 60)
print("Step 3. Training Data")
print("=" * 60)

print("x shape:", x.shape)
print("y shape:", y.shape)

print("\n처음 5개 x:")
print(x[:5])

print("\n처음 5개 y:")
print(y[:5])


# ------------------------------------------------------------
# Step 4. Dataset 만들기
# ------------------------------------------------------------

dataset = TensorDataset(x, y)


print("\n" + "=" * 60)
print("Step 4. Dataset")
print("=" * 60)

print("Dataset Size:", len(dataset))


# ------------------------------------------------------------
# Step 5. DataLoader 만들기
# ------------------------------------------------------------
#
# Batch Size = 16
#
# 전체 Sample 100개를
# 여러 Batch로 나누어 제공한다.
# ------------------------------------------------------------

train_loader = DataLoader(
    dataset,
    batch_size=16,
    shuffle=True
)


print("\n" + "=" * 60)
print("Step 5. DataLoader")
print("=" * 60)

print("Batch Size:", 16)
print("Number of Batches:", len(train_loader))


# ------------------------------------------------------------
# Step 6. 첫 번째 Batch Shape 확인
# ------------------------------------------------------------

x_batch, y_batch = next(iter(train_loader))


print("\n" + "=" * 60)
print("Step 6. Batch Shape")
print("=" * 60)

print("x_batch shape:", x_batch.shape)
print("y_batch shape:", y_batch.shape)


# ------------------------------------------------------------
# Step 7. Model 만들기
# ------------------------------------------------------------
#
# Input
# [Batch, 1]
#      ↓
# Linear(1 → 1)
#      ↓
# Prediction
# [Batch, 1]
#
# ŷ = wx + b
# ------------------------------------------------------------

model = nn.Linear(1, 1)


print("\n" + "=" * 60)
print("Step 7. Model")
print("=" * 60)

print(model)


# ------------------------------------------------------------
# Step 8. Loss Function 설정
# ------------------------------------------------------------

criterion = nn.MSELoss()


# ------------------------------------------------------------
# Step 9. Optimizer 설정
# ------------------------------------------------------------

optimizer = torch.optim.SGD(
    model.parameters(),
    lr=0.01
)


print("\n" + "=" * 60)
print("Step 8~9. Loss / Optimizer")
print("=" * 60)

print("Loss Function:")
print(criterion)

print("\nOptimizer:")
print(optimizer)


# ------------------------------------------------------------
# Step 10. 학습 전 Parameter 확인
# ------------------------------------------------------------

weight_before = model.weight.item()
bias_before = model.bias.item()


print("\n" + "=" * 60)
print("Step 10. 학습 전 Parameter")
print("=" * 60)

print(f"Weight : {weight_before:.6f}")
print(f"Bias   : {bias_before:.6f}")


# ------------------------------------------------------------
# Step 11. Epoch 수 설정
# ------------------------------------------------------------

num_epochs = 50


# Epoch별 Loss 저장
train_losses = []


print("\n" + "=" * 60)
print("Step 11. Training 설정")
print("=" * 60)

print("Number of Epochs:", num_epochs)
print("Number of Batches:", len(train_loader))


# ============================================================
# Step 12. Epoch Training 시작
# ============================================================

print("\n" + "=" * 60)
print("Training Start")
print("=" * 60)


for epoch in range(num_epochs):

    # --------------------------------------------------------
    # ① Training Mode
    # --------------------------------------------------------

    model.train()


    # --------------------------------------------------------
    # ② Epoch Loss 초기화
    # --------------------------------------------------------

    total_loss = 0.0


    # --------------------------------------------------------
    # ③ 모든 Batch 반복
    # --------------------------------------------------------

    for x_batch, y_batch in train_loader:


        # ----------------------------------------------------
        # Training Step 1
        # Gradient 초기화
        # ----------------------------------------------------

        optimizer.zero_grad()


        # ----------------------------------------------------
        # Training Step 2
        # Forward
        # ----------------------------------------------------

        pred = model(x_batch)


        # ----------------------------------------------------
        # Training Step 3
        # Loss 계산
        # ----------------------------------------------------

        loss = criterion(
            pred,
            y_batch
        )


        # ----------------------------------------------------
        # Training Step 4
        # Backward
        #
        # Gradient 계산
        # ----------------------------------------------------

        loss.backward()


        # ----------------------------------------------------
        # Training Step 5
        # Parameter Update
        # ----------------------------------------------------

        optimizer.step()


        # ----------------------------------------------------
        # Batch Loss 누적
        # ----------------------------------------------------

        total_loss += loss.item()


    # --------------------------------------------------------
    # ④ Epoch 평균 Loss 계산
    # --------------------------------------------------------

    epoch_loss = (
        total_loss
        / len(train_loader)
    )


    # --------------------------------------------------------
    # ⑤ Epoch Loss 저장
    # --------------------------------------------------------

    train_losses.append(epoch_loss)


    # --------------------------------------------------------
    # ⑥ 일정 Epoch마다 결과 출력
    # --------------------------------------------------------

    if (epoch + 1) % 10 == 0:

        print(
            f"Epoch "
            f"{epoch + 1:2d}/{num_epochs} | "
            f"Loss: {epoch_loss:.6f}"
        )


# ============================================================
# Training 완료
# ============================================================

print("\n" + "=" * 60)
print("Training Complete")
print("=" * 60)

# ============================================================
# Step 13. 학습 후 Parameter 확인
# ============================================================

weight_after = model.weight.item()
bias_after = model.bias.item()


print("\n" + "=" * 60)
print("학습 전 / 후 Parameter 비교")
print("=" * 60)

print("[학습 전]")
print(f"Weight : {weight_before:.6f}")
print(f"Bias   : {bias_before:.6f}")

print("\n[학습 후]")
print(f"Weight : {weight_after:.6f}")
print(f"Bias   : {bias_after:.6f}")

print("\n[목표값]")
print("Weight : 2")
print("Bias   : 1")

# ============================================================
# Step 14. Epoch Loss 그래프
# ============================================================

plt.figure(figsize=(8, 5))

plt.plot(
    range(1, num_epochs + 1),
    train_losses,
    marker="o"
)

plt.title("Training Loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")

plt.grid(True)

plt.show()

# ============================================================
# Step 15. 새로운 데이터 Prediction
# ============================================================

model.eval()


# 새로운 Input
x_new = torch.tensor([
    [5.0]
])


with torch.no_grad():

    y_pred = model(x_new)


print("\n" + "=" * 60)
print("Prediction")
print("=" * 60)

print("Input x:", x_new.item())

print(
    "Prediction:",
    y_pred.item()
)

print(
    "Target:",
    2 * x_new.item() + 1
)
