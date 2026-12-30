import torch
import torch.nn as nn

# --------------------------------
# 1. 데이터
# --------------------------------
x = torch.tensor([[2.0]])
target = torch.tensor([[1.0]])

# --------------------------------
# 2. 모델
# --------------------------------
model = nn.Linear(1, 1)

# --------------------------------
# 3. Loss Function
# --------------------------------
criterion = nn.MSELoss()

# --------------------------------
# 4. Learning Rate
# --------------------------------
learning_rate = 0.1

# --------------------------------
# 초기 Parameter 확인
# --------------------------------
print("=== Before Training ===")
print("Weight:", model.weight.data)
print("Bias  :", model.bias.data)

# --------------------------------
# 5. Forward
# --------------------------------
prediction = model(x)

# --------------------------------
# 6. Loss
# --------------------------------
loss = criterion(prediction, target)

print("\nPrediction:", prediction.item())
print("Loss      :", loss.item())

# --------------------------------
# 7. Backward
# --------------------------------
loss.backward()

print("\n=== Gradient ===")
print("Weight Gradient:", model.weight.grad)
print("Bias Gradient  :", model.bias.grad)

# --------------------------------
# 8. 직접 Parameter Update
# --------------------------------
with torch.no_grad():
    model.weight -= learning_rate * model.weight.grad
    model.bias   -= learning_rate * model.bias.grad

# --------------------------------
# 9. Update 결과 확인
# --------------------------------
print("\n=== After Update ===")
print("Weight:", model.weight.data)
print("Bias  :", model.bias.data)

# --------------------------------
# 10. Gradient 초기화
# --------------------------------
model.zero_grad()