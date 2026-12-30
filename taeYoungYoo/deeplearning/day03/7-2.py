# Mini 실습 ② — 첫 Batch Prediction 확인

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


# 2. 첫 번째 Test Batch 가져오기
dataiter = iter(test_loader)

images, targets = next(dataiter)


# 3. 입력 Shape 확인
print("Images Shape :", images.shape)
print("Targets Shape:", targets.shape)


# 4. Prediction 수행
with torch.no_grad():

    outputs = model(images)


# 5. Output Shape 확인
print("Outputs Shape:", outputs.shape)


# 6. 첫 Sample의 Output 확인
print(
    "First Output:",
    outputs[0]
)


# 7. 예측 Class 구하기
preds = torch.argmax(
    outputs,
    dim=1
)


# 8. Prediction Shape 확인
print(
    "Preds Shape:",
    preds.shape
)


# 9. 처음 10개 Prediction / Target
print(
    "Predictions:",
    preds[:10]
)

print(
    "Targets:",
    targets[:10]
)


# 10. 하나씩 비교
for i in range(10):

    print(
        f"Sample {i}: "
        f"Prediction={preds[i].item()}, "
        f"Target={targets[i].item()}"
    )