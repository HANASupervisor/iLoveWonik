# Mini 실습 ② — Loss 변화 관찰

import torch
import torch.nn as nn
import torch.optim as optim
import matplotlib.pyplot as plt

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


# 6. Epoch 설정
epochs = 10


# 7. Epoch별 Loss 저장
epoch_losses = []


# 8. Training Loop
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

    # Loss 저장
    epoch_losses.append(
        average_loss
    )

    # Loss 출력
    print(
        f"Epoch [{epoch+1}/{epochs}], "
        f"Loss: {average_loss:.4f}"
    )


# 9. Loss Curve
plt.plot(
    range(1, epochs + 1),
    epoch_losses,
    marker="o"
)

plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.title("MNIST Training Loss")
plt.grid(True)

plt.show()