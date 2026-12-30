import torch
import torch.nn as nn
import torch.optim as optim

# ----------------------------------
# 1. 데이터
# y = 2x + 3
# ----------------------------------

x = torch.tensor([
    [1.0],
    [2.0],
    [3.0],
    [4.0]
])

target = torch.tensor([
    [5.0],
    [7.0],
    [9.0],
    [11.0]
])

# ----------------------------------
# 2. Model
# ----------------------------------

model = nn.Linear(1, 1)

# ----------------------------------
# 3. Loss Function
# ----------------------------------

criterion = nn.MSELoss()

# ----------------------------------
# 4. Optimizer
# ----------------------------------

optimizer = optim.SGD(
    model.parameters(),
    lr=0.01
)

# ----------------------------------
# 초기 Parameter
# ----------------------------------

print("=== Initial Parameter ===")
print("Weight:", model.weight.item())
print("Bias  :", model.bias.item())

# ----------------------------------
# 5. Training Loop
# ----------------------------------

for epoch in range(20):

    # Gradient 초기화
    optimizer.zero_grad()

    # Forward
    prediction = model(x)

    # Loss
    loss = criterion(
        prediction,
        target
    )

    # Backward
    loss.backward()

    # Parameter Update
    optimizer.step()

    print(
        f"Epoch {epoch+1:02d} | "
        f"Loss: {loss.item():.4f}"
    )

# ----------------------------------
# 6. 최종 Parameter
# ----------------------------------

print("\n=== Final Parameter ===")
print("Weight:", model.weight.item())
print("Bias  :", model.bias.item())