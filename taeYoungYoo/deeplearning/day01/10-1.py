import torch
import torch.nn as nn
import torch.optim as optim

# 1. Data
x = torch.tensor([
    [1.0],
    [2.0],
    [3.0],
    [4.0]
])

y = torch.tensor([
    [3.0],
    [5.0],
    [7.0],
    [9.0]
])

# 2. Model
model = nn.Linear(1, 1)

# 3. Loss Function
criterion = nn.MSELoss()
