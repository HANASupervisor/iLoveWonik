# ============================================
# 장표 70. PyTorch에서 Learning Rate 설정하기
# ============================================

import torch
import torch.nn as nn
import torch.optim as optim


# --------------------------------------------
# Step 1. 간단한 Model 만들기
# --------------------------------------------

model = nn.Linear(1, 1)

print("=== Model ===")
print(model)


# --------------------------------------------
# Step 2. 초기 Weight / Bias 확인
# --------------------------------------------

print("\n=== 초기 Parameter ===")

for name, param in model.named_parameters():
    print(name, "=", param.data)


# --------------------------------------------
# Step 3. Learning Rate 설정
# --------------------------------------------

learning_rate = 0.01

optimizer = optim.SGD(
    model.parameters(),
    lr=learning_rate
)

print("\n=== Learning Rate ===")
print("lr =", optimizer.param_groups[0]["lr"])


# --------------------------------------------
# Step 4. Input / Target 준비
# --------------------------------------------

x = torch.tensor([[2.0]])
target = torch.tensor([[1.0]])

print("\n=== Data ===")
print("Input :", x.item())
print("Target:", target.item())


# --------------------------------------------
# Step 5. Loss Function
# --------------------------------------------

criterion = nn.MSELoss()


# --------------------------------------------
# Step 6. Forward
# --------------------------------------------

prediction = model(x)
loss = criterion(prediction, target)

print("\n=== Forward ===")
print("Prediction:", prediction.item())
print("Loss      :", loss.item())


# --------------------------------------------
# Step 7. 기존 Gradient 초기화
# --------------------------------------------

optimizer.zero_grad()


# --------------------------------------------
# Step 8. Gradient 계산
# --------------------------------------------

loss.backward()

print("\n=== Gradient ===")

for name, param in model.named_parameters():
    print(name, "gradient =", param.grad)


# --------------------------------------------
# Step 9. Update 전 Weight 확인
# --------------------------------------------

before_weight = model.weight.item()
before_bias = model.bias.item()

print("\n=== Update 전 ===")
print("Weight:", before_weight)
print("Bias  :", before_bias)


# --------------------------------------------
# Step 10. Weight / Bias Update
# --------------------------------------------

optimizer.step()


# --------------------------------------------
# Step 11. Update 후 확인
# --------------------------------------------

after_weight = model.weight.item()
after_bias = model.bias.item()

print("\n=== Update 후 ===")
print("Weight:", after_weight)
print("Bias  :", after_bias)


# --------------------------------------------
# Step 12. Parameter 변화량 확인
# --------------------------------------------

print("\n=== Parameter 변화량 ===")
print("Weight 변화:", after_weight - before_weight)
print("Bias 변화  :", after_bias - before_bias)


#################### 6 - 3 #########################
# ============================================================
# 장표 71. Mini 실습 — Learning Rate를 바꿔보자
# PyTorch Optimizer 버전
# ============================================================
import torch
import torch.nn as nn
import torch.optim as optim
import matplotlib.pyplot as plt


# ------------------------------------------------------------
# 학습 함수
# ------------------------------------------------------------

def train_with_optimizer(learning_rate, steps=30):

    # 동일한 결과 비교를 위해 seed 고정
    torch.manual_seed(0)

    # Model
    model = nn.Linear(
        in_features=1,
        out_features=1
    )

    # Optimizer
    optimizer = optim.SGD(
        model.parameters(),
        lr=learning_rate
    )

    # Loss Function
    criterion = nn.MSELoss()

    # Data
    x = torch.tensor([[2.0]])
    target = torch.tensor([[1.0]])

    loss_history = []


    for step in range(steps):

        # 1. Gradient 초기화
        optimizer.zero_grad()

        # 2. Forward
        prediction = model(x)

        # 3. Loss
        loss = criterion(
            prediction,
            target
        )

        # 4. Gradient 계산
        loss.backward()

        # 5. Parameter Update
        optimizer.step()

        # Loss 저장
        loss_history.append(
            loss.item()
        )

    return loss_history


# ------------------------------------------------------------
# Learning Rate 비교
# ------------------------------------------------------------

learning_rates = [
    0.001,
    0.01,
    0.5
]

for lr in learning_rates:

    losses = train_with_optimizer(
        learning_rate=lr,
        steps=30
    )

    plt.plot(
        losses,
        label=f"lr = {lr}"
    )


plt.xlabel("Step")
plt.ylabel("Loss")
plt.title("Learning Rate Comparison")
plt.legend()
plt.grid()

plt.show()