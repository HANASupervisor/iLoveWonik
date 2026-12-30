# Mini 실습 ③ — Learning Rate 바꿔보기

import torch
import torch.nn as nn
import torch.optim as optim
import matplotlib.pyplot as plt

from torchvision import datasets, transforms
from torch.utils.data import DataLoader


# -------------------------
# 1. Dataset / DataLoader
# -------------------------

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


# -------------------------
# 2. Model 생성 함수
# -------------------------

def create_model():

    return nn.Sequential(
        nn.Flatten(),
        nn.Linear(784, 128),
        nn.ReLU(),
        nn.Linear(128, 10)
    )


# -------------------------
# 3. Loss Function
# -------------------------

criterion = nn.CrossEntropyLoss()


# -------------------------
# 4. 실험 설정
# -------------------------

learning_rates = [
    0.1,
    0.01,
    0.001
]

epochs = 10

results = {}


# -------------------------
# 5. Learning Rate별 Training
# -------------------------

for lr in learning_rates:

    torch.manual_seed(42)

    model = create_model()

    optimizer = optim.SGD(
        model.parameters(),
        lr=lr
    )

    epoch_losses = []

    print(
        f"\nLearning Rate = {lr}"
    )

    for epoch in range(epochs):

        running_loss = 0.0

        for images, labels in train_loader:

            # 1. Gradient 초기화
            optimizer.zero_grad()

            # 2. Forward
            outputs = model(images)

            # 3. Loss
            loss = criterion(
                outputs,
                labels
            )

            # 4. Backward
            loss.backward()

            # 5. Parameter Update
            optimizer.step()

            # 6. Batch Loss 누적
            running_loss += loss.item()

        # Epoch 평균 Loss
        average_loss = (
            running_loss
            / len(train_loader)
        )

        epoch_losses.append(
            average_loss
        )

        print(
            f"Epoch [{epoch+1}/{epochs}], "
            f"Loss: {average_loss:.4f}"
        )

    results[lr] = epoch_losses


# -------------------------
# 6. Loss Curve 비교
# -------------------------

for lr, losses in results.items():

    plt.plot(
        range(1, epochs + 1),
        losses,
        marker="o",
        label=f"lr={lr}"
    )

plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.title("Learning Rate Comparison")

plt.legend()
plt.grid(True)

plt.show()