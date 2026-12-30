import torch

# 1. Input / Target
x = torch.tensor(2.0)
target = torch.tensor(1.0)

# 2. Weight
w = torch.tensor(
    0.1,
    requires_grad=True
)

# 3. Forward
prediction = x * w

# 4. Loss
loss = (prediction - target) ** 2

# 5. backward() 전 확인
print("Before backward:", w.grad)

# 6. Backward
loss.backward()

# 7. 결과 확인
print("Weight:", w.item())
print("Prediction:", prediction.item())
print("Target:", target.item())
print("Loss:", loss.item())
print("Gradient:", w.grad.item())