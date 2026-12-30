import torch
import torch.nn as nn

target = torch.tensor([1.0])

# 왜 MSELOSS 바로 안쓰는가
criterion = nn.MSELoss()

prediction = torch.tensor([0.5])

loss = criterion(prediction, target)

print('Prediction :', prediction.item())
print('Target :', target.item())
print('Loss :', loss.item())


# ------------------------------
# Day 3 - Part 2
# PYTORCH로 Loss 직접 계산하기 
# 
# 학습 목표
# 1. Prediction과 Target의 의미를 이해한다.
# 2. Loss Function으로 Loss를 계산한다.
# 3. Prediction이 Target에 가까워질수록
#    Loss가 작아지는 것을 확인한다.
# 4. MSE Loss와 Cross Entropy Loss용도를 구분한다.
# ------------------------------

# Pytorch 준비
import torch
import torch.nn as nn

print('PyTorch Version :', torch.__version__)

# Step 1. Prediction과 Target 만들기
print("\n===== Step 1. Prediction과 Target =====")

prediction = torch.tensor([0.3])
target = torch.tensor([1.0])

print("Prediction :", prediction)
print("Target     :", target)


# 설명
#
# Prediction = 모델의 예측값
# Target     = 실제 정답
#
# Prediction = 0.3
# Target     = 1.0
#
# 두 값에는 차이가 있습니다.


# ============================================================
# Step 2. MSE Loss Function 만들기
# ============================================================

print("\n===== Step 2. MSE Loss Function =====")

criterion = nn.MSELoss()

print("Loss Function :", criterion)


# criterion
#     ↓
# Loss를 계산하는 방법
#
# nn.MSELoss()
#     ↓
# 숫자 예측(회귀)에서 많이 사용하는 Loss Function


# ============================================================
# Step 3. Loss 계산하기
# ============================================================

print("\n===== Step 3. Loss 계산 =====")

loss = criterion(prediction, target)

print("Loss Tensor :", loss)
print("Loss Value  :", loss.item())


# Prediction = 0.3
# Target     = 1.0
#
# MSE
#
# (0.3 - 1.0)^2
#
# = (-0.7)^2
#
# = 0.49


# ============================================================
# Step 4. Prediction을 Target에 가깝게 변경
# ============================================================

print("\n===== Step 4. Prediction 변경 =====")

prediction = torch.tensor([0.9])

loss = criterion(prediction, target)

print("Prediction :", prediction.item())
print("Target     :", target.item())
print("Loss       :", loss.item())


# Prediction = 0.9
# Target     = 1.0
#
# (0.9 - 1.0)^2
#
# = 0.01
#
# Prediction이 Target에 가까워지면서
# Loss가 작아졌습니다.


# ============================================================
# Step 5. 두 Prediction 비교
# ============================================================

print("\n===== Step 5. 결과 비교 =====")

prediction1 = torch.tensor([0.3])
prediction2 = torch.tensor([0.9])

loss1 = criterion(prediction1, target)
loss2 = criterion(prediction2, target)

print("Target =", target.item())

print()
print("Prediction =", prediction1.item(),
      "Loss =", loss1.item())

print("Prediction =", prediction2.item(),
      "Loss =", loss2.item())


# 핵심
#
# Prediction = 0.3 → Loss ≈ 0.49
#
# Prediction = 0.9 → Loss ≈ 0.01
#
# Prediction이 Target에 가까울수록
# Loss가 작아집니다.


# ============================================================
# Step 6. 여러 Prediction 값을 비교
# ============================================================

print("\n===== Step 6. 여러 Prediction 비교 =====")

target = torch.tensor([1.0])

values = [
    0.1,
    0.5,
    0.8,
    0.9,
    0.99,
    1.0
]

print("Target =", target.item())
print()

for value in values:

    prediction = torch.tensor([value])

    loss = criterion(
        prediction,
        target
    )

    print(
        f"Prediction = {value:>4} "
        f"→ Loss = {loss.item():.6f}"
    )


# 예상 결과
#
# Prediction =  0.1 → Loss = 0.810000
# Prediction =  0.5 → Loss = 0.250000
# Prediction =  0.8 → Loss = 0.040000
# Prediction =  0.9 → Loss = 0.010000
# Prediction = 0.99 → Loss = 0.000100
# Prediction =  1.0 → Loss = 0.000000


# ============================================================
# Step 7. MSE를 직접 계산
# ============================================================

print("\n===== Step 7. MSE 직접 계산 =====")

prediction_value = 0.8
target_value = 1.0

manual_loss = (
    prediction_value - target_value
) ** 2

print("Prediction :", prediction_value)
print("Target     :", target_value)

print("Manual MSE :", manual_loss)


# 계산
#
# (0.8 - 1.0)^2
#
# = (-0.2)^2
#
# = 0.04


# ============================================================
# Step 8. 직접 계산 vs PyTorch 비교
# ============================================================

print("\n===== Step 8. 직접 계산 vs PyTorch =====")

prediction = torch.tensor([0.8])
target = torch.tensor([1.0])

criterion = nn.MSELoss()

pytorch_loss = criterion(
    prediction,
    target
)

manual_loss = (
    prediction.item()
    - target.item()
) ** 2

print("Manual Loss  :", manual_loss)
print("PyTorch Loss :", pytorch_loss.item())


# 두 결과가 거의 동일한 것을 확인합니다.


# ============================================================
# Step 9. 여러 데이터의 MSE
# ============================================================

print("\n===== Step 9. 여러 데이터의 MSE =====")

prediction = torch.tensor([
    0.8,
    0.5,
    0.9
])

target = torch.tensor([
    1.0,
    1.0,
    1.0
])

loss = criterion(
    prediction,
    target
)

print("Prediction :", prediction)
print("Target     :", target)
print("MSE Loss   :", loss.item())


# 내부 계산의 의미
#
# Prediction    Target
#
#    0.8   →     1.0
#    0.5   →     1.0
#    0.9   →     1.0
#
# 각각
#
# (Prediction - Target)^2
#
# 계산 후 평균
#
#        ↓
#
#      MSE Loss


# ============================================================
# Step 10. 각 데이터의 제곱 오차 확인
# ============================================================

print("\n===== Step 10. 각 데이터의 오차 =====")

squared_errors = (
    prediction - target
) ** 2

print("Squared Errors :", squared_errors)

mean_loss = squared_errors.mean()

print("Mean Loss      :", mean_loss.item())


# PyTorch MSELoss와 비교
print(
    "nn.MSELoss     :",
    criterion(prediction, target).item()
)


# ============================================================
# Step 11. Cross Entropy Loss
# ============================================================

print("\n===== Step 11. Cross Entropy Loss =====")


# Class가 3개 있다고 가정
#
# Class 0
# Class 1
# Class 2
#
# 정답 = Class 2


logits = torch.tensor([
    [0.2, 0.5, 2.0]
])

target_class = torch.tensor([2])

criterion_ce = nn.CrossEntropyLoss()

loss_ce = criterion_ce(
    logits,
    target_class
)

print("Logits :", logits)
print("Target Class :", target_class.item())

print(
    "Cross Entropy Loss :",
    loss_ce.item()
)


# 주의
#
# CrossEntropyLoss에는
# 일반적으로 Softmax를 직접 적용하지 않은
# logits를 전달합니다.


# ============================================================
# Step 12. 정답 Class 점수를 높이면?
# ============================================================

print(
    "\n===== Step 12. 정답 Class 점수 변경 ====="
)


target_class = torch.tensor([2])


# ------------------------------------------------------------
# Model A
# 정답 Class 2의 점수가 상대적으로 낮음
# ------------------------------------------------------------

prediction_a = torch.tensor([
    [0.2, 0.5, 1.0]
])


# ------------------------------------------------------------
# Model B
# 정답 Class 2의 점수가 매우 높음
# ------------------------------------------------------------

prediction_b = torch.tensor([
    [0.2, 0.5, 5.0]
])


loss_a = criterion_ce(
    prediction_a,
    target_class
)

loss_b = criterion_ce(
    prediction_b,
    target_class
)


print("Target Class = 2")

print()

print(
    "Model A :",
    prediction_a.tolist(),
    "Loss =",
    loss_a.item()
)

print(
    "Model B :",
    prediction_b.tolist(),
    "Loss =",
    loss_b.item()
)


# 정답 Class의 상대적인 점수가 높아지면
#
#       ↓
#
# Cross Entropy Loss가 작아집니다.


# ============================================================
# Step 13. MSE Loss와 Cross Entropy Loss 정리
# ============================================================

print("\n===== Step 13. Loss Function 정리 =====")

print("""
숫자 예측
    ↓
Regression
    ↓
nn.MSELoss()


Class 예측
    ↓
Classification
    ↓
nn.CrossEntropyLoss()
""")


# ============================================================
# Step 14. Mini 실습
# Prediction 값을 직접 변경해 보세요.
# ============================================================

print("\n===== Step 14. Mini 실습 =====")

target = torch.tensor([1.0])

criterion = nn.MSELoss()


# 아래 값을 직접 변경해 보세요.
prediction = torch.tensor([0.5])


loss = criterion(
    prediction,
    target
)


print(
    "Prediction :",
    prediction.item()
)

print(
    "Target     :",
    target.item()
)

print(
    "Loss       :",
    loss.item()
)


# 다음 값을 차례로 넣어보세요.
#
# prediction = 0.0
# prediction = 0.2
# prediction = 0.5
# prediction = 0.7
# prediction = 0.9
# prediction = 0.99
# prediction = 1.0


# ============================================================
# Step 15. 최종 정리
# ============================================================

print("\n===== Part 2 실습 정리 =====")

print("""
Prediction
     │
     │
     ├──────────────┐
     │              │
     ↓              ↓
   모델 예측     Loss Function
                    ↑
                    │
Target ─────────────┘
                    │
                    ↓
                   Loss


핵심:

Prediction이 Target에 가까워질수록
Loss는 일반적으로 작아집니다.

신경망 학습에서는
이 Loss를 줄이는 방향으로
모델의 Parameter를 변경합니다.
""")