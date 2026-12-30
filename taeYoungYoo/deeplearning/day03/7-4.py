# Mini 실습 ④ — 전체 Test Accuracy 계산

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


# 1. Evaluation Mode
model.eval()


# 2. 누적 변수 초기화
correct = 0
total = 0


# 3. Gradient 계산 없이 평가
with torch.no_grad():

    # 4. 모든 Test Batch 반복
    for images, targets in test_loader:

        # Forward
        outputs = model(images)

        # Prediction
        preds = torch.argmax(
            outputs,
            dim=1
        )

        # 맞은 개수 누적
        correct += (
            preds == targets
        ).sum().item()

        # 전체 Sample 수 누적
        total += targets.size(0)


# 5. 전체 Test Accuracy
test_accuracy = correct / total


# 6. 결과 출력
print(
    "Total Correct:",
    correct
)

print(
    "Total Samples:",
    total
)

print(
    "Test Accuracy:",
    test_accuracy
)

print(
    f"Test Accuracy: "
    f"{test_accuracy * 100:.2f}%"
)