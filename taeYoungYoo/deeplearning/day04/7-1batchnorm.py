# Mini 실습: BatchNorm Model 만들기

import torch
import torch.nn as nn

from torchvision import datasets, transforms
from torch.utils.data import DataLoader


# =========================
# 1. Dataset
# =========================

transform = transforms.ToTensor()

train_dataset = datasets.MNIST(
    root="./data",
    train=True,
    download=True,
    transform=transform
)

train_loader = DataLoader(
    train_dataset,
    batch_size=64,
    shuffle=True
)


# =========================
# 2. BatchNorm Model
# =========================

class BatchNormModel(nn.Module):

    def __init__(self):
        super().__init__()

        self.fc1 = nn.Linear(784, 128)
        self.bn1 = nn.BatchNorm1d(128)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(128, 10)

    def forward(self, x):

        x = x.view(x.size(0), -1)

        x = self.fc1(x)
        x = self.bn1(x)
        x = self.relu(x)
        x = self.fc2(x)

        return x


# =========================
# 3. Model 생성
# =========================

model = BatchNormModel()

print("=== Model Structure ===")
print(model)


# =========================
# 4. 첫 Batch
# =========================

x_batch, y_batch = next(iter(train_loader))

print("\n=== Batch Shape ===")
print("Input :", x_batch.shape)
print("Target:", y_batch.shape)


# =========================
# 5. Forward
# =========================

model.train()

output = model(x_batch)

print("\n=== Model Output ===")
print("Output:", output.shape)


# =========================
# 6. Layer별 Shape 확인
# =========================

x = x_batch.view(x_batch.size(0), -1)

print("\n=== Layer Shape ===")
print("Flatten   :", x.shape)

x = model.fc1(x)
print("Linear    :", x.shape)

x = model.bn1(x)
print("BatchNorm :", x.shape)

x = model.relu(x)
print("ReLU      :", x.shape)

x = model.fc2(x)
print("Output    :", x.shape)