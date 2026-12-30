# Mini 실습 ③ — 첫 Batch Accuracy 계산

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


# 2. 첫 번째 Test Batch
dataiter = iter(test_loader)

images, targets = next(dataiter)


# 3. Shape 확인
print("Images Shape :", images.shape)
print("Targets Shape:", targets.shape)


# 4. Prediction
with torch.no_grad():

    outputs = model(images)

    preds = torch.argmax(
        outputs,
        dim=1
    )


# 5. Shape 확인
print("Outputs Shape:", outputs.shape)
print("Preds Shape  :", preds.shape)


# 6. Prediction / Target 비교
matches = preds == targets

print(
    "Matches:",
    matches
)


# 7. 맞은 개수
correct = matches.sum().item()


# 8. 전체 개수
total = targets.size(0)


# 9. Accuracy
batch_accuracy = correct / total


# 10. 결과 출력
print(
    "Batch 크기:",
    total
)

print(
    "맞은 개수:",
    correct
)

print(
    "첫 Batch Accuracy:",
    batch_accuracy
)

print(
    f"첫 Batch Accuracy: "
    f"{batch_accuracy * 100:.2f}%"
)