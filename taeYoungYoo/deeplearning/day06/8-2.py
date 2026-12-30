# ============================================================
# 34. Mini 실습 — Model 구조를 변경해 보자
#
# 실습 목표
# 1. Baseline CNN 확인
# 2. Channel 수 변경
# 3. Shape 다시 계산
# 4. Linear 입력 크기 수정
# 5. Training / Evaluation
# 6. Test Accuracy 비교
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
EPOCHS = 5


device = torch.device(
    "mps"
    if torch.backends.mps.is_available()
    else "cuda"
    if torch.cuda.is_available()
    else "cpu"
)


print("=" * 70)
print("CNN Model Structure Experiment")
print("=" * 70)

print("Device       :", device)
print("Batch Size   :", BATCH_SIZE)
print("Learning Rate:", LEARNING_RATE)
print("Epochs       :", EPOCHS)


# ============================================================
# 3. Dataset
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


print("\n[Dataset]")

print(
    "Train Dataset :",
    len(train_dataset)
)

print(
    "Test Dataset  :",
    len(test_dataset)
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
# 6. Baseline CNN
# ============================================================

class BaselineCNN(nn.Module):

    def __init__(self):
        super().__init__()

        self.features = nn.Sequential(

            # [B, 1, 28, 28]
            nn.Conv2d(
                1,
                16,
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
                16,
                32,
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

        self.classifier = nn.Sequential(

            nn.Flatten(),

            # 32 × 7 × 7 = 1568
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
# 7. Small CNN
# Channel : 1 → 8 → 16
# ============================================================

class SmallCNN(nn.Module):

    def __init__(self):
        super().__init__()

        self.features = nn.Sequential(

            # [B, 1, 28, 28]
            nn.Conv2d(
                1,
                8,
                kernel_size=3,
                padding=1
            ),

            # [B, 8, 28, 28]
            nn.ReLU(),

            # [B, 8, 14, 14]
            nn.MaxPool2d(2),

            # [B, 8, 14, 14]
            nn.Conv2d(
                8,
                16,
                kernel_size=3,
                padding=1
            ),

            # [B, 16, 14, 14]
            nn.ReLU(),

            # [B, 16, 7, 7]
            nn.MaxPool2d(2)
        )

        self.classifier = nn.Sequential(

            nn.Flatten(),

            # 16 × 7 × 7 = 784
            nn.Linear(
                16 * 7 * 7,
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
# 8. Large CNN
# Channel : 1 → 32 → 64
# ============================================================

class LargeCNN(nn.Module):

    def __init__(self):
        super().__init__()

        self.features = nn.Sequential(

            nn.Conv2d(
                1,
                32,
                kernel_size=3,
                padding=1
            ),

            nn.ReLU(),

            nn.MaxPool2d(2),

            nn.Conv2d(
                32,
                64,
                kernel_size=3,
                padding=1
            ),

            nn.ReLU(),

            nn.MaxPool2d(2)
        )

        self.classifier = nn.Sequential(

            nn.Flatten(),

            # 64 × 7 × 7 = 3136
            nn.Linear(
                64 * 7 * 7,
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
# 9. Hidden Size CNN
# Hidden : 128 → 256
# ============================================================

class Hidden256CNN(nn.Module):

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

            nn.MaxPool2d(2),

            nn.Conv2d(
                16,
                32,
                kernel_size=3,
                padding=1
            ),

            nn.ReLU(),

            nn.MaxPool2d(2)
        )

        self.classifier = nn.Sequential(

            nn.Flatten(),

            nn.Linear(
                32 * 7 * 7,
                256
            ),

            nn.ReLU(),

            nn.Linear(
                256,
                10
            )
        )


    def forward(self, x):

        x = self.features(x)

        x = self.classifier(x)

        return x

# ============================================================
# 10. Shape Check Function
# ============================================================

def check_shape(
    model,
    model_name
):

    print("\n")
    print("=" * 70)
    print(
        f"{model_name} - Shape Check"
    )
    print("=" * 70)


    x = torch.randn(
        64,
        1,
        28,
        28
    )


    print(
        "Input :",
        x.shape
    )


    for layer in model.features:

        x = layer(x)

        print(
            f"{layer.__class__.__name__:12}",
            "→",
            x.shape
        )


    x = model.classifier(x)


    print(
        "Final Output :",
        x.shape
    )

# ============================================================
# 11. Shape 확인
# ============================================================

check_shape(
    BaselineCNN(),
    "Baseline CNN"
)

check_shape(
    SmallCNN(),
    "Small CNN"
)

check_shape(
    LargeCNN(),
    "Large CNN"
)

check_shape(
    Hidden256CNN(),
    "Hidden 256 CNN"
)

# ============================================================
# 12. Training Function
# ============================================================

def train_model(
    model,
    train_loader,
    epochs=5
):

    criterion = nn.CrossEntropyLoss()

    optimizer = torch.optim.Adam(
        model.parameters(),
        lr=LEARNING_RATE
    )


    model = model.to(device)


    loss_history = []


    for epoch in range(epochs):

        model.train()

        running_loss = 0.0

        correct = 0
        total = 0


        for images, labels in train_loader:

            images = images.to(device)
            labels = labels.to(device)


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


            # Loss 누적
            running_loss += (
                loss.item()
            )


            # Training Accuracy
            predicted = outputs.argmax(
                dim=1
            )


            total += labels.size(0)


            correct += (
                predicted == labels
            ).sum().item()


        # Epoch 평균 Loss
        avg_loss = (
            running_loss
            / len(train_loader)
        )


        train_accuracy = (
            100
            * correct
            / total
        )


        loss_history.append(
            avg_loss
        )


        print(
            f"Epoch [{epoch + 1}/{epochs}] "
            f"Loss: {avg_loss:.4f} "
            f"Train Accuracy: "
            f"{train_accuracy:.2f}%"
        )


    return (
        model,
        loss_history
    )

# ============================================================
# 13. Evaluation Function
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


            outputs = model(images)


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
# 14. Baseline Experiment
# ============================================================

print("\n")
print("=" * 70)
print("Experiment 1 - Baseline CNN")
print("=" * 70)


baseline_model = BaselineCNN()


baseline_model, baseline_loss = train_model(
    baseline_model,
    train_loader,
    EPOCHS
)


baseline_accuracy = evaluate_model(
    baseline_model,
    test_loader
)


print(
    f"\nBaseline Test Accuracy: "
    f"{baseline_accuracy:.2f}%"
)

# ============================================================
# 15. Small CNN Experiment
# ============================================================

print("\n")
print("=" * 70)
print("Experiment 2 - Small CNN")
print("=" * 70)


small_model = SmallCNN()


small_model, small_loss = train_model(
    small_model,
    train_loader,
    EPOCHS
)


small_accuracy = evaluate_model(
    small_model,
    test_loader
)


print(
    f"\nSmall CNN Test Accuracy: "
    f"{small_accuracy:.2f}%"
)

# ============================================================
# 16. Large CNN Experiment
# ============================================================

print("\n")
print("=" * 70)
print("Experiment 3 - Large CNN")
print("=" * 70)


large_model = LargeCNN()


large_model, large_loss = train_model(
    large_model,
    train_loader,
    EPOCHS
)


large_accuracy = evaluate_model(
    large_model,
    test_loader
)


print(
    f"\nLarge CNN Test Accuracy: "
    f"{large_accuracy:.2f}%"
)

# ============================================================
# 17. Hidden Size Experiment
# ============================================================

print("\n")
print("=" * 70)
print("Experiment 4 - Hidden Size 256")
print("=" * 70)


hidden_model = Hidden256CNN()


hidden_model, hidden_loss = train_model(
    hidden_model,
    train_loader,
    EPOCHS
)


hidden_accuracy = evaluate_model(
    hidden_model,
    test_loader
)


print(
    f"\nHidden 256 Test Accuracy: "
    f"{hidden_accuracy:.2f}%"
)

# ============================================================
# 18. Final Result Comparison
# ============================================================

print("\n")
print("=" * 70)
print("Model Comparison Result")
print("=" * 70)


print(
    f"Baseline CNN   "
    f"| Conv: 16 → 32 "
    f"| Flatten: 1568 "
    f"| Hidden: 128 "
    f"| Accuracy: "
    f"{baseline_accuracy:.2f}%"
)


print(
    f"Small CNN      "
    f"| Conv: 8 → 16 "
    f"| Flatten: 784 "
    f"| Hidden: 128 "
    f"| Accuracy: "
    f"{small_accuracy:.2f}%"
)


print(
    f"Large CNN      "
    f"| Conv: 32 → 64 "
    f"| Flatten: 3136 "
    f"| Hidden: 128 "
    f"| Accuracy: "
    f"{large_accuracy:.2f}%"
)


print(
    f"Hidden 256 CNN "
    f"| Conv: 16 → 32 "
    f"| Flatten: 1568 "
    f"| Hidden: 256 "
    f"| Accuracy: "
    f"{hidden_accuracy:.2f}%"
)

# ============================================================
# 19. Loss Curve Comparison
# ============================================================

plt.figure(
    figsize=(9, 5)
)


plt.plot(
    range(1, EPOCHS + 1),
    baseline_loss,
    marker="o",
    label="Baseline"
)


plt.plot(
    range(1, EPOCHS + 1),
    small_loss,
    marker="o",
    label="Small CNN"
)


plt.plot(
    range(1, EPOCHS + 1),
    large_loss,
    marker="o",
    label="Large CNN"
)


plt.plot(
    range(1, EPOCHS + 1),
    hidden_loss,
    marker="o",
    label="Hidden 256"
)


plt.xlabel(
    "Epoch"
)

plt.ylabel(
    "Training Loss"
)

plt.title(
    "CNN Model Training Loss Comparison"
)

plt.xticks(
    range(1, EPOCHS + 1)
)

plt.legend()

plt.grid()

plt.show()

# ============================================================
# 20. Test Accuracy Comparison
# ============================================================

model_names = [
    "Baseline",
    "Small",
    "Large",
    "Hidden256"
]


accuracies = [
    baseline_accuracy,
    small_accuracy,
    large_accuracy,
    hidden_accuracy
]


plt.figure(
    figsize=(8, 5)
)


plt.bar(
    model_names,
    accuracies
)


plt.ylabel(
    "Test Accuracy (%)"
)


plt.title(
    "CNN Model Test Accuracy Comparison"
)


plt.ylim(
    0,
    100
)


plt.show()


# ============================================================
# 21. Optional - Batch Size 변경
# ============================================================

train_loader_32 = DataLoader(
    train_dataset,
    batch_size=32,
    shuffle=True
)


images, labels = next(
    iter(train_loader_32)
)


print(
    "Batch Size 32 Input Shape :",
    images.shape
)





