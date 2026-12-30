# Mini 실습 — MNIST Training Loop 완성하기

import torch
import torch.nn as nn
import torch.optim as optim

from torchvision import datasets, transforms
from torch.utils.data import DataLoader


torch.manual_seed(42)


# 1. Dataset
transform = transforms.ToTensor()

train_dataset = datasets.MNIST(
    root="./data",
    train=True,
    download=True,
    transform=transform
)


# 2. DataLoader
train_loader = DataLoader(
    train_dataset,
    batch_size=64,
    shuffle=True
)


# 3. Model
model = nn.Sequential(
    nn.Flatten(),
    nn.Linear(784, 128),
    nn.ReLU(),
    nn.Linear(128, 10)
)


# 4. Loss Function
criterion = nn.CrossEntropyLoss()


# 5. Optimizer
optimizer = optim.SGD(
    model.parameters(),
    lr=0.01
)


# 6. Training
epochs = 500

for epoch in range(epochs):

    running_loss = 0.0

    for images, labels in train_loader:

        # Gradient 초기화
        optimizer.zero_grad()

        # Forward
        outputs = model(images)

        # Loss
        loss = criterion(
            outputs,
            labels
        )

        # Backward
        loss.backward()

        # Parameter Update
        optimizer.step()

        # Batch Loss 누적
        running_loss += loss.item()

    # Epoch 평균 Loss
    average_loss = (
        running_loss
        / len(train_loader)
    )

    print(
        f"Epoch [{epoch+1}/{epochs}], "
        f"Loss: {average_loss:.4f}"
    )