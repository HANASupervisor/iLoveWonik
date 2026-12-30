# Mini 실습 ⑤ — 맞은 Prediction과 틀린 Prediction 찾아보기

import matplotlib.pyplot as plt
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
images, labels = next(
    iter(test_loader)
)


# 3. Prediction
with torch.no_grad():

    outputs = model(images)

    predictions = outputs.argmax(
        dim=1
    )


# 4. Prediction / Target 확인
print(
    "Prediction:",
    predictions[:10]
)

print(
    "Target:",
    labels[:10]
)


# 5. Correct / Wrong 확인
matches = (
    predictions == labels
)

print(
    "Matches:",
    matches[:10]
)


# 6. Correct / Wrong 개수
correct_count = matches.sum().item()

wrong_count = (
    predictions != labels
).sum().item()


print(
    "Correct:",
    correct_count
)

print(
    "Wrong:",
    wrong_count
)


# 7. 틀린 Sample 위치
wrong_indices = (
    predictions != labels
).nonzero(as_tuple=True)[0]


print(
    "Wrong Indices:",
    wrong_indices
)


# 8. 틀린 Prediction 출력
for i in wrong_indices:

    index = i.item()

    print(
        f"Sample {index}: "
        f"Prediction="
        f"{predictions[index].item()}, "
        f"Target="
        f"{labels[index].item()}"
    )


# 9. 첫 번째 Wrong Image 확인
if len(wrong_indices) > 0:

    index = wrong_indices[0].item()

    plt.imshow(
        images[index].squeeze(),
        cmap="gray"
    )

    plt.title(
        f"Prediction: "
        f"{predictions[index].item()} "
        f"/ Target: "
        f"{labels[index].item()}"
    )

    plt.axis("off")
    plt.show()


