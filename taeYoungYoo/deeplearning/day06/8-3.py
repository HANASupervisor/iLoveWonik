# ============================================================
# 35. 선택 실습 — Epoch를 변경하면?
#
# 실습 목표
# 동일한 CNN Model에서 Epoch만 변경하여
# Training Loss와 Test Accuracy를 비교한다.
#
# 비교
# Epoch = 1
# Epoch = 5
# 선택 확장 : Epoch = 10
# ============================================================


# ============================================================
# 1. Library Import
# ============================================================

import torch
import torch.nn as nn

from torchvision import datasets
from torchvision.transforms import ToTensor

from torch.utils.data import DataLoader

import matplotlib.pyplot as plt


# ============================================================
# 2. 기본 설정
# ============================================================

BATCH_SIZE = 64
LEARNING_RATE = 0.001


# Device 설정
device = torch.device(
    "mps"
    if torch.backends.mps.is_available()
    else "cuda"
    if torch.cuda.is_available()
    else "cpu"
)


print("=" * 60)
print("Epoch 변경 실험")
print("=" * 60)

print("Device :", device)
print("Batch Size :", BATCH_SIZE)
print("Learning Rate :", LEARNING_RATE)


# ============================================================
# 3. FashionMNIST Dataset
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


print("\n[Dataset]")

print(
    "Train Dataset Size :",
    len(train_dataset)
)

print(
    "Test Dataset Size :",
    len(test_dataset)
)


# ============================================================
# 4. DataLoader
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
# 5. FashionMNIST Class Names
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
# 6. CNN Model
# ============================================================

class CNNClassifier(nn.Module):

    def __init__(self):

        super().__init__()

        # --------------------------------------------
        # Feature Extraction
        # --------------------------------------------

        self.features = nn.Sequential(

            # [B, 1, 28, 28]
            nn.Conv2d(
                in_channels=1,
                out_channels=16,
                kernel_size=3,
                padding=1
            ),

            # [B, 16, 28, 28]
            nn.ReLU(),

            # [B, 16, 14, 14]
            nn.MaxPool2d(
                kernel_size=2
            ),

            # [B, 16, 14, 14]
            nn.Conv2d(
                in_channels=16,
                out_channels=32,
                kernel_size=3,
                padding=1
            ),

            # [B, 32, 14, 14]
            nn.ReLU(),

            # [B, 32, 7, 7]
            nn.MaxPool2d(
                kernel_size=2
            )
        )

        # --------------------------------------------
        # Classification
        # --------------------------------------------

        self.classifier = nn.Sequential(

            # [B, 32, 7, 7]
            # →
            # [B, 1568]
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

# ============================================================
# 7. Training Function
# ============================================================

def train_model(
    model,
    train_loader,
    criterion,
    optimizer,
    epochs
):

    train_loss_history = []


    print("\n")
    print("=" * 60)
    print(
        f"Training Start - Epoch = {epochs}"
    )
    print("=" * 60)


    for epoch in range(epochs):

        # Training Mode
        model.train()

        running_loss = 0.0

        correct = 0
        total = 0


        for images, labels in train_loader:

            images = images.to(device)

            labels = labels.to(device)


            # ----------------------------------------
            # 1. Gradient 초기화
            # ----------------------------------------

            optimizer.zero_grad()


            # ----------------------------------------
            # 2. Forward
            # ----------------------------------------

            outputs = model(images)


            # ----------------------------------------
            # 3. Loss 계산
            # ----------------------------------------

            loss = criterion(
                outputs,
                labels
            )


            # ----------------------------------------
            # 4. Backward
            # ----------------------------------------

            loss.backward()


            # ----------------------------------------
            # 5. Parameter Update
            # ----------------------------------------

            optimizer.step()


            # ----------------------------------------
            # Loss 누적
            # ----------------------------------------

            running_loss += (
                loss.item()
            )


            # ----------------------------------------
            # Training Accuracy 계산
            # ----------------------------------------

            predicted = outputs.argmax(
                dim=1
            )


            total += labels.size(0)


            correct += (
                predicted == labels
            ).sum().item()


        # --------------------------------------------
        # Epoch 평균 Loss
        # --------------------------------------------

        avg_loss = (
            running_loss
            / len(train_loader)
        )


        train_loss_history.append(
            avg_loss
        )


        # --------------------------------------------
        # Epoch Training Accuracy
        # --------------------------------------------

        train_accuracy = (
            100
            * correct
            / total
        )


        print(
            f"Epoch [{epoch + 1}/{epochs}] "
            f"Loss: {avg_loss:.4f} "
            f"Train Accuracy: "
            f"{train_accuracy:.2f}%"
        )


    return train_loss_history

# ============================================================
# 8. Evaluation Function
# ============================================================

def evaluate_model(
    model,
    test_loader
):

    model.eval()

    correct = 0
    total = 0


    with torch.no_grad():

        for images, labels in test_loader:

            images = images.to(device)

            labels = labels.to(device)


            # Forward
            outputs = model(images)


            # Prediction
            predicted = outputs.argmax(
                dim=1
            )


            total += labels.size(0)


            correct += (
                predicted == labels
            ).sum().item()


    accuracy = (
        100
        * correct
        / total
    )


    return accuracy

# ============================================================
# 9. Experiment 1
# Epoch = 1
# ============================================================

EPOCHS_1 = 1


# 새로운 Model
model_epoch_1 = CNNClassifier().to(
    device
)


# Loss Function
criterion_1 = nn.CrossEntropyLoss()


# 새로운 Optimizer
optimizer_1 = torch.optim.Adam(
    model_epoch_1.parameters(),
    lr=LEARNING_RATE
)


# Training
loss_history_1 = train_model(
    model_epoch_1,
    train_loader,
    criterion_1,
    optimizer_1,
    EPOCHS_1
)


# Evaluation
accuracy_epoch_1 = evaluate_model(
    model_epoch_1,
    test_loader
)


print("\n")
print("=" * 60)
print("Epoch = 1 Result")
print("=" * 60)

print(
    f"Final Training Loss : "
    f"{loss_history_1[-1]:.4f}"
)

print(
    f"Test Accuracy : "
    f"{accuracy_epoch_1:.2f}%"
)

# ============================================================
# 10. Experiment 2
# Epoch = 5
# ============================================================

EPOCHS_5 = 5


# 반드시 새로운 Model 생성
model_epoch_5 = CNNClassifier().to(
    device
)


# 새로운 Loss Function
criterion_5 = nn.CrossEntropyLoss()


# 새로운 Optimizer
optimizer_5 = torch.optim.Adam(
    model_epoch_5.parameters(),
    lr=LEARNING_RATE
)


# Training
loss_history_5 = train_model(
    model_epoch_5,
    train_loader,
    criterion_5,
    optimizer_5,
    EPOCHS_5
)


# Evaluation
accuracy_epoch_5 = evaluate_model(
    model_epoch_5,
    test_loader
)


print("\n")
print("=" * 60)
print("Epoch = 5 Result")
print("=" * 60)

print(
    f"Final Training Loss : "
    f"{loss_history_5[-1]:.4f}"
)

print(
    f"Test Accuracy : "
    f"{accuracy_epoch_5:.2f}%"
)

# ============================================================
# 11. Result Comparison
# ============================================================

print("\n")
print("=" * 60)
print("Epoch Comparison")
print("=" * 60)


print(
    f"Epoch 1"
)

print(
    f"  Final Loss     : "
    f"{loss_history_1[-1]:.4f}"
)

print(
    f"  Test Accuracy  : "
    f"{accuracy_epoch_1:.2f}%"
)


print("-" * 60)


print(
    f"Epoch 5"
)

print(
    f"  Final Loss     : "
    f"{loss_history_5[-1]:.4f}"
)

print(
    f"  Test Accuracy  : "
    f"{accuracy_epoch_5:.2f}%"
)

# ============================================================
# 12. Epoch 5 Loss Curve
# ============================================================

plt.figure(
    figsize=(7, 4)
)


plt.plot(
    range(
        1,
        EPOCHS_5 + 1
    ),
    loss_history_5,
    marker="o"
)


plt.xlabel(
    "Epoch"
)


plt.ylabel(
    "Training Loss"
)


plt.title(
    "Training Loss - Epoch 5"
)


plt.xticks(
    range(
        1,
        EPOCHS_5 + 1
    )
)


plt.grid()


plt.show()

# ============================================================
# 13. Prediction
# Epoch = 5 Model 사용
# ============================================================

images, labels = next(
    iter(test_loader)
)


images = images.to(device)

labels = labels.to(device)


model_epoch_5.eval()


with torch.no_grad():

    outputs = model_epoch_5(
        images
    )

    predicted = outputs.argmax(
        dim=1
    )

# ============================================================
# 14. Prediction Visualization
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
# 15. Optional Experiment
# Epoch = 10
# ============================================================

EPOCHS_10 = 10


model_epoch_10 = CNNClassifier().to(
    device
)


criterion_10 = nn.CrossEntropyLoss()


optimizer_10 = torch.optim.Adam(
    model_epoch_10.parameters(),
    lr=LEARNING_RATE
)


loss_history_10 = train_model(
    model_epoch_10,
    train_loader,
    criterion_10,
    optimizer_10,
    EPOCHS_10
)


accuracy_epoch_10 = evaluate_model(
    model_epoch_10,
    test_loader
)


print("\n")
print("=" * 60)
print("Epoch = 10 Result")
print("=" * 60)


print(
    f"Final Training Loss : "
    f"{loss_history_10[-1]:.4f}"
)


print(
    f"Test Accuracy : "
    f"{accuracy_epoch_10:.2f}%"
)

# ============================================================
# 16. Final Comparison
# ============================================================

print("\n")
print("=" * 70)
print("Final Epoch Comparison")
print("=" * 70)


print(
    f"Epoch 1  | "
    f"Loss: {loss_history_1[-1]:.4f} | "
    f"Accuracy: {accuracy_epoch_1:.2f}%"
)


print(
    f"Epoch 5  | "
    f"Loss: {loss_history_5[-1]:.4f} | "
    f"Accuracy: {accuracy_epoch_5:.2f}%"
)


print(
    f"Epoch 10 | "
    f"Loss: {loss_history_10[-1]:.4f} | "
    f"Accuracy: {accuracy_epoch_10:.2f}%"
)

# ============================================================
# 17. Loss Curve Comparison
# ============================================================

plt.figure(
    figsize=(8, 5)
)


plt.plot(
    range(
        1,
        EPOCHS_1 + 1
    ),
    loss_history_1,
    marker="o",
    label="Epoch 1"
)


plt.plot(
    range(
        1,
        EPOCHS_5 + 1
    ),
    loss_history_5,
    marker="o",
    label="Epoch 5"
)


plt.plot(
    range(
        1,
        EPOCHS_10 + 1
    ),
    loss_history_10,
    marker="o",
    label="Epoch 10"
)


plt.xlabel(
    "Epoch"
)


plt.ylabel(
    "Training Loss"
)


plt.title(
    "Training Loss Comparison"
)


plt.legend()

plt.grid()

plt.show()






