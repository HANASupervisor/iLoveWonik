# Mini 실습 — CNN을 실제로 학습해 보자

import torch
from torchvision import datasets, transforms
from torch.utils.data import DataLoader
import torch.nn as nn

# 1. Transform
transform = transforms.ToTensor()


# 2. FashionMNIST Dataset
train_dataset = datasets.FashionMNIST(
    root="./data",
    train=True,
    download=True,
    transform=transform
)

batch_size = 64

train_loader = DataLoader(
    train_dataset,
    batch_size=batch_size,
    shuffle=True
)


model = nn.Sequential(

    nn.Conv2d(
        1,
        16,
        kernel_size=3,
        padding=1
    ),

    nn.ReLU(),

    nn.MaxPool2d(2),

    nn.Conv2d(
        16,
        32,
        kernel_size=3,
        padding=1
    ),

    nn.ReLU(),

    nn.MaxPool2d(2),

    nn.Flatten(),

    nn.Linear(
        32 * 7 * 7,
        128
    ),

    nn.ReLU(),

    nn.Linear(
        128,
        10
    )
)


# ---------------------------------
# 1. Loss Function
# ---------------------------------
criterion = nn.CrossEntropyLoss()

# ---------------------------------
# 2. Optimizer
# ---------------------------------
optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.001
)

# ---------------------------------
# 3. Training Mode
# ---------------------------------
model.train()

# ---------------------------------
# 4. 첫 Batch 가져오기
# ---------------------------------
images, labels = next(
    iter(train_loader)
)

print("images:", images.shape)
print("labels:", labels.shape)

# ---------------------------------
# 5. Gradient 초기화
# ---------------------------------
optimizer.zero_grad()

# ---------------------------------
# 6. Forward
# ---------------------------------
outputs = model(images)

print("outputs:", outputs.shape)

# ---------------------------------
# 7. Loss
# ---------------------------------
loss = criterion(
    outputs,
    labels
)

# ---------------------------------
# 8. Backward
# ---------------------------------
loss.backward()

# ---------------------------------
# 9. Parameter Update
# ---------------------------------
optimizer.step()

# ---------------------------------
# 10. Loss 확인
# ---------------------------------
print(
    "Loss:",
    loss.item()
)