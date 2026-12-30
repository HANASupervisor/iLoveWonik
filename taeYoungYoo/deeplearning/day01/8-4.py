import torch

# 1. Tensor 생성
w = torch.tensor(
    2.0,
    requires_grad=True
)

# 2. backward() 전 확인
print("Initial Gradient:", w.grad)

# 3. 첫 번째 Gradient 계산
y1 = w ** 2
y1.backward()

print("1st Gradient:", w.grad)

# 4. 두 번째 Gradient 계산
y2 = w ** 2
y2.backward()

print("2nd Gradient:", w.grad)

# 5. Gradient 초기화
w.grad.zero_()

print("After zero:", w.grad)

# 6. 초기화 후 다시 계산
y3 = w ** 2
y3.backward()

print("New Gradient:", w.grad)