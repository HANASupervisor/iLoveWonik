import torch
import torch.nn as nn

# 1. Model
model = nn.Sequential(
    nn.Linear(2, 4),
    nn.ReLU(),
    nn.Linear(4, 1)
)

# 2. Data
x = torch.tensor([[1.0, 2.0]])
target = torch.tensor([[1.0]])

# 3. Loss Function
criterion = nn.MSELoss()

# 4. Forward
prediction = model(x)
loss = criterion(prediction, target)

print('Prediction:', prediction.item())
print("Loss:", loss.item())

# 5. Backward 이전
print('\n=== Before backward ===')
for name, param in model.named_parameters():
    print(name, ':', param.grad)

# 6. Backpropagation
loss.backward()

# 7. Gradient 확인
print('\n=== After backward ===')

for name, param in model.named_parameters():
    print(f"\n{name}")
    print("Parameter shape:", param.shape)
    print("Gradient shape:", param.grad.shape)
    print('Gradient:')
    print(param.grad)


###### 7 - 2 #######
import torch
import torch.nn as nn

torch.manual_seed(42)

# 1. Model
model = nn.Sequential(
    nn.Linear(2, 4),
    nn.ReLU(),
    nn.Linear(4, 1)
)

# 2. Parameter 확인
print("=== Parameters ===")

for name, param in model.named_parameters():
    print(name, param.shape)


# 3. Data
x = torch.tensor([[1.0, 2.0]])
target = torch.tensor([[1.0]])


# 4. Forward
prediction = model(x)


# 5. Loss
criterion = nn.MSELoss()
loss = criterion(prediction, target)

print("\nPrediction:", prediction.item())
print("Loss:", loss.item())


# 6. Backward 전
print("\n=== Before Backward ===")

for name, param in model.named_parameters():
    print(name, ":", param.grad)


# 7. Backpropagation
loss.backward()


# 8. Backward 후
print("\n=== After Backward ===")

for name, param in model.named_parameters():

    print(f"\n{name}")

    print("Parameter shape :", param.shape)
    print("Gradient shape  :", param.grad.shape)

    print("Parameter:")
    print(param.data)

    print("Gradient:")
    print(param.grad)


### Autograd에대해 공부해라 ###
import torch

x = torch.tensor(2.0, requires_grad=True)
y = x * 3
z = y ** 2

z.backward(retain_graph=True)
print(x.grad)

z.backward(retain_graph=True)
print(x.grad)

z.backward()
print(x.grad)

