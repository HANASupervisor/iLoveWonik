# Mini 실습 ① — 하나의 Batch만 학습하기

# ============================================================
# Mini 실습 ① — 하나의 Batch만 학습하기
#
# 목표
# DataLoader에서 하나의 Batch만 가져와
#
# zero_grad
#     ↓
# Forward
#     ↓
# Loss
#     ↓
# Backward
#     ↓
# optimizer.step
#
# 전체 Training Step을 직접 확인한다.
# ============================================================


# ------------------------------------------------------------
# Step 1. Library Import
# ------------------------------------------------------------

import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader


# ------------------------------------------------------------
# Step 2. Random Seed 설정
# ------------------------------------------------------------

torch.manual_seed(0)


# ------------------------------------------------------------
# Step 3. Training Data 준비
# ------------------------------------------------------------
# 목표 관계
#
# y = 2x + 1
#
# x = 1 → y = 3
# x = 2 → y = 5
# x = 3 → y = 7
# ...

x = torch.arange(
    1,
    9,
    dtype=torch.float32
).unsqueeze(1)

y = 2 * x + 1


print("=" * 50)
print("Step 3. Training Data")
print("=" * 50)

print("x:")
print(x)

print("\ny:")
print(y)

print("\nx shape:", x.shape)
print("y shape:", y.shape)


# ------------------------------------------------------------
# Step 4. Dataset 만들기
# ------------------------------------------------------------

dataset = TensorDataset(x, y)

print("\n" + "=" * 50)
print("Step 4. Dataset")
print("=" * 50)

print("Dataset Size:", len(dataset))


# ------------------------------------------------------------
# Step 5. DataLoader 만들기
# ------------------------------------------------------------
# 전체 Sample = 8
# Batch Size   = 4
#
# 따라서 총 2개의 Batch가 만들어진다.

train_loader = DataLoader(
    dataset,
    batch_size=4,
    shuffle=True
)

print("\n" + "=" * 50)
print("Step 5. DataLoader")
print("=" * 50)

print("Number of Batches:", len(train_loader))


# ------------------------------------------------------------
# Step 6. 하나의 Batch만 가져오기
# ------------------------------------------------------------

x_batch, y_batch = next(iter(train_loader))


print("\n" + "=" * 50)
print("Step 6. 하나의 Batch 가져오기")
print("=" * 50)

print("x_batch:")
print(x_batch)

print("\ny_batch:")
print(y_batch)

print("\nx_batch shape:", x_batch.shape)
print("y_batch shape:", y_batch.shape)


# ------------------------------------------------------------
# Step 7. Model 만들기
# ------------------------------------------------------------
#
# Input
# [4, 1]
#    ↓
# Linear(1 → 1)
#    ↓
# Prediction
# [4, 1]
#
# Model
# y = wx + b
#
# 목표
# w → 2
# b → 1

model = nn.Linear(1, 1)


print("\n" + "=" * 50)
print("Step 7. Model")
print("=" * 50)

print(model)


# ------------------------------------------------------------
# Step 8. Loss Function 준비
# ------------------------------------------------------------

criterion = nn.MSELoss()


# ------------------------------------------------------------
# Step 9. Optimizer 준비
# ------------------------------------------------------------

optimizer = torch.optim.SGD(
    model.parameters(),
    lr=0.01
)


print("\n" + "=" * 50)
print("Step 8~9. Loss / Optimizer")
print("=" * 50)

print("Loss Function:")
print(criterion)

print("\nOptimizer:")
print(optimizer)


# ------------------------------------------------------------
# Step 10. Training Mode 설정
# ------------------------------------------------------------

model.train()


# ------------------------------------------------------------
# Step 11. 학습 전 Weight / Bias 확인
# ------------------------------------------------------------

weight_before = model.weight.detach().clone()
bias_before = model.bias.detach().clone()


print("\n" + "=" * 50)
print("Step 11. 학습 전 Parameter")
print("=" * 50)

print("Weight:")
print(weight_before)

print("\nBias:")
print(bias_before)


# ============================================================
# 이제 하나의 Batch Training 시작
# ============================================================


# ------------------------------------------------------------
# Training Step ①
# Gradient 초기화
# ------------------------------------------------------------

optimizer.zero_grad()


print("\n" + "=" * 50)
print("Training Step ① optimizer.zero_grad()")
print("=" * 50)

print("Gradient를 초기화했습니다.")

print("\nWeight Gradient:")
print(model.weight.grad)

print("\nBias Gradient:")
print(model.bias.grad)


# ------------------------------------------------------------
# Training Step ②
# Forward
# ------------------------------------------------------------

pred = model(x_batch)


print("\n" + "=" * 50)
print("Training Step ② Forward")
print("=" * 50)

print("Input:")
print(x_batch)

print("\nPrediction:")
print(pred)

print("\nInput Shape:")
print(x_batch.shape)

print("\nPrediction Shape:")
print(pred.shape)


# ------------------------------------------------------------
# Training Step ③
# Loss 계산
# ------------------------------------------------------------

loss = criterion(
    pred,
    y_batch
)

# optimizer.step() 이후 비교하기 위해
# 현재 Loss 값을 저장한다.
loss_before = loss.item()


print("\n" + "=" * 50)
print("Training Step ③ Loss")
print("=" * 50)

print("Prediction:")
print(pred)

print("\nTarget:")
print(y_batch)

print("\nLoss:")
print(loss_before)


# ------------------------------------------------------------
# Training Step ④
# Backward
# ------------------------------------------------------------

loss.backward()


print("\n" + "=" * 50)
print("Training Step ④ Backward")
print("=" * 50)

print("loss.backward() 실행 완료")

print("\nWeight Gradient:")
print(model.weight.grad)

print("\nBias Gradient:")
print(model.bias.grad)


# ------------------------------------------------------------
# Step 12. Backward 후 Weight 확인
# ------------------------------------------------------------
#
# 중요
#
# backward()
#     ↓
# Gradient 계산
#
# Weight Update는 아직 일어나지 않는다.

weight_after_backward = model.weight.detach().clone()
bias_after_backward = model.bias.detach().clone()


print("\n" + "=" * 50)
print("Backward 후 Parameter 확인")
print("=" * 50)

print("학습 전 Weight:")
print(weight_before)

print("\nBackward 후 Weight:")
print(weight_after_backward)

print("\n학습 전 Bias:")
print(bias_before)

print("\nBackward 후 Bias:")
print(bias_after_backward)


# Weight가 같은지 확인

print("\nWeight가 같은가?")
print(
    torch.equal(
        weight_before,
        weight_after_backward
    )
)

print("\nBias가 같은가?")
print(
    torch.equal(
        bias_before,
        bias_after_backward
    )
)


# ------------------------------------------------------------
# Training Step ⑤
# Optimizer Update
# ------------------------------------------------------------

optimizer.step()


print("\n" + "=" * 50)
print("Training Step ⑤ optimizer.step()")
print("=" * 50)

print("Parameter Update 완료")


# ------------------------------------------------------------
# Step 13. 학습 후 Weight / Bias 확인
# ------------------------------------------------------------

weight_after = model.weight.detach().clone()
bias_after = model.bias.detach().clone()


print("\n" + "=" * 50)
print("Step 13. 학습 후 Parameter")
print("=" * 50)

print("학습 전 Weight:")
print(weight_before)

print("\n학습 후 Weight:")
print(weight_after)

print("\n학습 전 Bias:")
print(bias_before)

print("\n학습 후 Bias:")
print(bias_after)


# 실제로 Parameter가 바뀌었는지 확인

print("\nWeight가 변경되었는가?")
print(
    not torch.equal(
        weight_before,
        weight_after
    )
)

print("\nBias가 변경되었는가?")
print(
    not torch.equal(
        bias_before,
        bias_after
    )
)


# ------------------------------------------------------------
# Step 14. 같은 Batch로 다시 Forward
# ------------------------------------------------------------
#
# optimizer.step() 이후
# 같은 Batch에 대한 Loss를 다시 계산한다.
#
# 여기서는 평가용 계산이므로
# Gradient가 필요하지 않다.

with torch.no_grad():

    pred_after = model(x_batch)

    loss_after = criterion(
        pred_after,
        y_batch
    )


print("\n" + "=" * 50)
print("Step 14. Update 후 다시 Forward")
print("=" * 50)

print("Prediction:")
print(pred_after)

print("\nUpdate 후 Loss:")
print(loss_after.item())


# ------------------------------------------------------------
# Step 15. 학습 전 / 후 Loss 비교
# ------------------------------------------------------------

print("\n" + "=" * 50)
print("Step 15. Loss 비교")
print("=" * 50)

print(
    f"Update 전 Loss : "
    f"{loss_before:.6f}"
)

print(
    f"Update 후 Loss : "
    f"{loss_after.item():.6f}"
)


# ------------------------------------------------------------
# Step 16. 최종 결과 정리
# ------------------------------------------------------------

print("\n" + "=" * 50)
print("최종 결과")
print("=" * 50)

print("\n[1] 학습 전 Weight")
print(weight_before)

print("\n[2] Backward 후 Weight")
print(weight_after_backward)

print("\n[3] Optimizer Step 후 Weight")
print(weight_after)

print("\n[4] Weight Gradient")
print(model.weight.grad)

print("\n[5] Loss")
print(
    f"{loss_before:.6f}"
    f" → "
    f"{loss_after.item():.6f}"
)