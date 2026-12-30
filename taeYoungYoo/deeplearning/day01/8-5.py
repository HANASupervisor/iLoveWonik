import torch

# ---------------------------------------
# 1. 데이터 준비
# ---------------------------------------

x = torch.tensor(2.0)
target = torch.tensor(4.0)


# ---------------------------------------
# 2. 학습할 Weight 생성
# ---------------------------------------

w = torch.tensor(
    0.5,
    requires_grad=True
)


# ---------------------------------------
# 3. Learning Rate / Epoch 설정
# ---------------------------------------

learning_rate = 0.1
epochs = 10


# ---------------------------------------
# 4. Training Loop
# ---------------------------------------

for epoch in range(epochs):

    # ① Forward
    prediction = x * w

    # ② Loss
    loss = (prediction - target) ** 2

    # ③ Backward
    loss.backward()

    # 현재 Gradient 확인
    gradient = w.grad.item()

    # ④ Weight Update
    with torch.no_grad():
        w -= learning_rate * w.grad

    # ⑤ 결과 출력
    print(
        f"Epoch {epoch + 1:2d} | "
        f"Prediction: {prediction.item():.4f} | "
        f"Loss: {loss.item():.4f} | "
        f"Gradient: {gradient:.4f} | "
        f"Weight: {w.item():.4f}"
    )

    # ⑥ Gradient 초기화
    w.grad.zero_()