# Mini 실습 ② — CrossEntropyLoss 계산하기

import torch
import torch.nn as nn

from torch.utils.data import DataLoader
from torchvision import datasets, transforms


# 1. Dataset
transform = transforms.ToTensor()

test_dataset = datasets.MNIST(
    root="./data",
    train=False,
    download=True,
    transform=transform
)


# 2. DataLoader
test_loader = DataLoader(
    test_dataset,
    batch_size=64,
    shuffle=False
)


# 3. Model
model = nn.Sequential(
    nn.Flatten(),
    nn.Linear(784, 128),
    nn.ReLU(),
    nn.Linear(128, 10)
)


# 4. Batch 하나 가져오기
images, labels = next(
    iter(test_loader)
)


# 5. Forward
outputs = model(images)


# 6. Shape 확인
print(
    "Outputs Shape:",
    outputs.shape
)

print(
    "Labels Shape:",
    labels.shape
)


# 7. Loss Function
criterion = nn.CrossEntropyLoss()


# 8. Loss 계산
loss = criterion(
    outputs,
    labels
)


# 9. 결과 확인
print(
    "Loss:",
    loss.item()
)

print(
    "Loss Shape:",
    loss.shape
)