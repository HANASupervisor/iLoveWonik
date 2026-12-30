import torch
import torch.nn as nn

from torchvision import datasets
from torchvision.transforms import ToTensor

from torch.utils.data import DataLoader

import matplotlib.pyplot as plt


# ============================================================
# 1. Setting
# ============================================================

BATCH_SIZE = 64
LEARNING_RATE = 0.001
EPOCHS = 5


device = torch.device(
    "mps"
    if torch.backends.mps.is_available()
    else "cuda"
    if torch.cuda.is_available()
    else "cpu"
)


# ============================================================
# 2. Dataset
# ============================================================

train_dataset = datasets.FashionMNIST(
    root="./data",
    train=True,
    download=True,
    transform=ToTensor()
)

test_dataset = datasets.FashionMNIST(
    root="./data",
    train=False,
    download=True,
    transform=ToTensor()
)


# ============================================================
# 3. DataLoader
# ============================================================

train_loader = DataLoader(
    train_dataset,
    batch_size=BATCH_SIZE,
    shuffle=True
)

test_loader = DataLoader(
    test_dataset,
    batch_size=BATCH_SIZE,
    shuffle=False
)


# ============================================================
# 4. Class Names
# ============================================================

class_names = [
    "T-shirt/top",
    "Trouser",
    "Pullover",
    "Dress",
    "Coat",
    "Sandal",
    "Shirt",
    "Sneaker",
    "Bag",
    "Ankle boot"
]


# ============================================================
# 5. CNN Model
# ============================================================

class CNNClassifier(nn.Module):

    def __init__(self):

        super().__init__()

        self.features = nn.Sequential(

            nn.Conv2d(
                1,
                16,
                kernel_size=3,
                padding=1
            ),

            nn.ReLU(),

            nn.MaxPool2d(
                2
            ),

            nn.Conv2d(
                16,
                32,
                kernel_size=3,
                padding=1
            ),

            nn.ReLU(),

            nn.MaxPool2d(
                2
            )
        )


        self.classifier = nn.Sequential(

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


    def forward(self, x):

        x = self.features(x)

        x = self.classifier(x)

        return x


model = CNNClassifier().to(
    device
)


# ============================================================
# 6. Loss / Optimizer
# ============================================================

criterion = nn.CrossEntropyLoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=LEARNING_RATE
)


# ============================================================
# 7. Training
# ============================================================

train_loss_history = []


for epoch in range(EPOCHS):

    model.train()

    running_loss = 0.0

    correct = 0
    total = 0


    for images, labels in train_loader:

        images = images.to(device)
        labels = labels.to(device)


        optimizer.zero_grad()


        outputs = model(images)


        loss = criterion(
            outputs,
            labels
        )


        loss.backward()


        optimizer.step()


        running_loss += loss.item()


        predicted = outputs.argmax(
            dim=1
        )


        total += labels.size(0)

        correct += (
            predicted == labels
        ).sum().item()


    avg_loss = (
        running_loss
        / len(train_loader)
    )


    train_loss_history.append(
        avg_loss
    )


    train_accuracy = (
        100
        * correct
        / total
    )


    print(
        f"Epoch [{epoch + 1}/{EPOCHS}] "
        f"Loss: {avg_loss:.4f} "
        f"Train Accuracy: "
        f"{train_accuracy:.2f}%"
    )


# ============================================================
# 8. Evaluation
# ============================================================

model.eval()

correct = 0
total = 0


with torch.no_grad():

    for images, labels in test_loader:

        images = images.to(device)
        labels = labels.to(device)


        outputs = model(images)


        predicted = outputs.argmax(
            dim=1
        )


        total += labels.size(0)

        correct += (
            predicted == labels
        ).sum().item()


test_accuracy = (
    100
    * correct
    / total
)


print(
    "\nTest Accuracy : "
    f"{test_accuracy:.2f}%"
)


# ============================================================
# 9. Prediction
# ============================================================

images, labels = next(
    iter(test_loader)
)

images = images.to(device)
labels = labels.to(device)


model.eval()

with torch.no_grad():

    outputs = model(images)

    predicted = outputs.argmax(
        dim=1
    )


# ============================================================
# 10. Prediction Visualization
# ============================================================

plt.figure(
    figsize=(10, 6)
)


for i in range(8):

    plt.subplot(
        2,
        4,
        i + 1
    )


    image = (
        images[i]
        .cpu()
        .squeeze()
    )


    actual = class_names[
        labels[i].item()
    ]


    pred = class_names[
        predicted[i].item()
    ]


    plt.imshow(
        image,
        cmap="gray"
    )


    plt.title(
        f"A: {actual}\n"
        f"P: {pred}",
        fontsize=8
    )


    plt.axis(
        "off"
    )


plt.tight_layout()

plt.show()


# ============================================================
# 11. Wrong Prediction
# ============================================================

wrong_indices = []


for i in range(
    len(labels)
):

    if predicted[i] != labels[i]:

        wrong_indices.append(
            i
        )


print(
    "Wrong Prediction Count :",
    len(wrong_indices)
)


# ============================================================
# 12. Wrong Prediction Visualization
# ============================================================

if len(wrong_indices) > 0:

    show_count = min(
        8,
        len(wrong_indices)
    )


    plt.figure(
        figsize=(10, 6)
    )


    for n in range(show_count):

        idx = wrong_indices[n]


        plt.subplot(
            2,
            4,
            n + 1
        )


        image = (
            images[idx]
            .cpu()
            .squeeze()
        )


        actual = class_names[
            labels[idx].item()
        ]


        pred = class_names[
            predicted[idx].item()
        ]


        plt.imshow(
            image,
            cmap="gray"
        )


        plt.title(
            f"A: {actual}\n"
            f"P: {pred}",
            fontsize=8
        )


        plt.axis(
            "off"
        )


    plt.tight_layout()

    plt.show()


# ============================================================
# 13. Training Loss Curve
# ============================================================

plt.figure(
    figsize=(7, 4)
)

plt.plot(
    range(1, EPOCHS + 1),
    train_loss_history,
    marker="o"
)

plt.xlabel(
    "Epoch"
)

plt.ylabel(
    "Loss"
)

plt.title(
    "Training Loss"
)

plt.grid()

plt.show()