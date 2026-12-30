# Mini 실습 ⑥ — Training Accuracy도 계산하면

import torch
import torch.nn as nn
import matplotlib.pyplot as plt

from torchvision import datasets
from torchvision.transforms import ToTensor
from torch.utils.data import DataLoader


# =====================================
# 1. Dataset
# =====================================

train_dataset = datasets.MNIST(
    root="./data",
    train=True,
    download=True,
    transform=ToTensor()
)

test_dataset = datasets.MNIST(
    root="./data",
    train=False,
    download=True,
    transform=ToTensor()
)


# =====================================
# 2. DataLoader
# =====================================

train_loader = DataLoader(
    train_dataset,
    batch_size=64,
    shuffle=True
)

test_loader = DataLoader(
    test_dataset,
    batch_size=64,
    shuffle=False
)


# =====================================
# 3. DNN Model
# =====================================

model = nn.Sequential(
    nn.Flatten(),
    nn.Linear(28 * 28, 128),
    nn.ReLU(),
    nn.Linear(128, 10)
)


# =====================================
# 4. Loss / Optimizer
# =====================================

criterion = nn.CrossEntropyLoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.001
)


# =====================================
# 5. Training
# =====================================

epochs = 3

model.train()

for epoch in range(epochs):

    for images, labels in train_loader:

        optimizer.zero_grad()

        outputs = model(images)

        loss = criterion(
            outputs,
            labels
        )

        loss.backward()

        optimizer.step()

    print(
        f"Epoch [{epoch + 1}/{epochs}], "
        f"Loss: {loss.item():.4f}"
    )


# --------------------------------
# Evaluation Mode
# --------------------------------

model.eval()


# --------------------------------
# 1. Training Accuracy
# --------------------------------

train_correct = 0
train_total = 0


with torch.no_grad():

    for images, targets in train_loader:

        # Forward
        outputs = model(images)

        # Prediction
        preds = torch.argmax(
            outputs,
            dim=1
        )

        # Correct 누적
        train_correct += (
            preds == targets
        ).sum().item()

        # Total 누적
        train_total += targets.size(0)


train_accuracy = (
    train_correct / train_total
)


# --------------------------------
# 2. Test Accuracy
# --------------------------------

test_correct = 0
test_total = 0


with torch.no_grad():

    for images, targets in test_loader:

        # Forward
        outputs = model(images)

        # Prediction
        preds = torch.argmax(
            outputs,
            dim=1
        )

        # Correct 누적
        test_correct += (
            preds == targets
        ).sum().item()

        # Total 누적
        test_total += targets.size(0)


test_accuracy = (
    test_correct / test_total
)


# --------------------------------
# 3. 비교
# --------------------------------

gap = (
    train_accuracy
    - test_accuracy
)


print(
    f"Training Accuracy: "
    f"{train_accuracy * 100:.2f}%"
)

print(
    f"Test Accuracy: "
    f"{test_accuracy * 100:.2f}%"
)

print(
    f"Accuracy Gap: "
    f"{gap * 100:.2f}%p"
)