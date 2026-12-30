import torch

# 1. Tensor 생성
w = torch.tensor(
    2.0,
    requires_grad=True
)

# 2. Forward 계산
y = w ** 2

# 3. backward() 전 Gradient 확인
print("Before backward:", w.grad)

# 4. Gradient 계산
y.backward()

# 5. Gradient 확인
print("w:", w.item())
print("y:", y.item())
print("Gradient:", w.grad.item())