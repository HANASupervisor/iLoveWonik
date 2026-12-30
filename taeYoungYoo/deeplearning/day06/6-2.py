# Mini 실습 ② — Prediction 만들기

import torch

import torch
import torch.nn as nn
import torch.optim as optim

from torch.utils.data import DataLoader
from torchvision import datasets, transforms


# ============================================================
# 1. Device 설정
# ============================================================

device = torch.device(
    "cuda" if torch.cuda.is_available()
    else "mps" if torch.backends.mps.is_available()
    else "cpu"
)

print("Device:", device)


# ============================================================
# 2. Dataset 전처리
# ============================================================

transform = transforms.ToTensor()


# ============================================================
# 3. FashionMNIST Dataset
# ============================================================

train_dataset = datasets.FashionMNIST(
    root="./data",
    train=True,
    download=True,
    transform=transform
)

test_dataset = datasets.FashionMNIST(
    root="./data",
    train=False,
    download=True,
    transform=transform
)


# ============================================================
# 4. DataLoader
# ============================================================

batch_size = 64

train_loader = DataLoader(
    train_dataset,
    batch_size=batch_size,
    shuffle=True
)

test_loader = DataLoader(
    test_dataset,
    batch_size=batch_size,
    shuffle=False
)

print("Train Dataset:", len(train_dataset))
print("Test Dataset :", len(test_dataset))
print("Train Batch 수:", len(train_loader))


# ============================================================
# 5. CNN Model 정의
# ============================================================

class CNN(nn.Module):

    def __init__(self):
        super().__init__()

        # ----------------------------------
        # Feature Extraction
        # ----------------------------------

        self.conv1 = nn.Conv2d(
            in_channels=1,
            out_channels=16,
            kernel_size=3,
            padding=1
        )

        self.relu1 = nn.ReLU()

        self.pool1 = nn.MaxPool2d(
            kernel_size=2,
            stride=2
        )

        self.conv2 = nn.Conv2d(
            in_channels=16,
            out_channels=32,
            kernel_size=3,
            padding=1
        )

        self.relu2 = nn.ReLU()

        self.pool2 = nn.MaxPool2d(
            kernel_size=2,
            stride=2
        )

        # ----------------------------------
        # Classification
        # ----------------------------------

        # 28 x 28
        # ↓ Pool
        # 14 x 14
        # ↓ Pool
        # 7 x 7

        self.fc = nn.Linear(
            32 * 7 * 7,
            10
        )

    def forward(self, x):

        # Input
        # [N, 1, 28, 28]

        x = self.conv1(x)

        # [N, 16, 28, 28]

        x = self.relu1(x)

        x = self.pool1(x)

        # [N, 16, 14, 14]

        x = self.conv2(x)

        # [N, 32, 14, 14]

        x = self.relu2(x)

        x = self.pool2(x)

        # [N, 32, 7, 7]

        x = torch.flatten(
            x,
            start_dim=1
        )

        # [N, 1568]

        x = self.fc(x)

        # [N, 10]

        return x


# ============================================================
# 6. Model 생성
# ============================================================

model = CNN().to(device)

print()
print("===== CNN Model =====")
print(model)


# ============================================================
# 7. Loss Function
# ============================================================

criterion = nn.CrossEntropyLoss()


# ============================================================
# 8. Optimizer
# ============================================================

optimizer = optim.Adam(
    model.parameters(),
    lr=0.001
)


# ============================================================
# 9. Epoch 설정
# ============================================================

epochs = 5


# ============================================================
# 10. Loss History 저장
# ============================================================

train_loss_history = []


# ============================================================
# 11. CNN Training Loop
# ============================================================

print()
print("===== Training Start =====")


for epoch in range(epochs):

    # --------------------------------------------------------
    # Step 1. Training Mode
    # --------------------------------------------------------

    model.train()


    # --------------------------------------------------------
    # Step 2. Epoch Loss 초기화
    # --------------------------------------------------------

    running_loss = 0.0


    # --------------------------------------------------------
    # Step 3. Batch Loop
    # --------------------------------------------------------

    for images, labels in train_loader:

        # Device 이동
        images = images.to(device)
        labels = labels.to(device)


        # ----------------------------------------------------
        # Step 4. Gradient 초기화
        # ----------------------------------------------------

        optimizer.zero_grad()


        # ----------------------------------------------------
        # Step 5. Forward
        # ----------------------------------------------------

        outputs = model(images)


        # ----------------------------------------------------
        # Step 6. Loss 계산
        # ----------------------------------------------------

        loss = criterion(
            outputs,
            labels
        )


        # ----------------------------------------------------
        # Step 7. Backward
        # ----------------------------------------------------

        loss.backward()


        # ----------------------------------------------------
        # Step 8. Parameter Update
        # ----------------------------------------------------

        optimizer.step()


        # ----------------------------------------------------
        # Step 9. Batch Loss 누적
        # ----------------------------------------------------

        running_loss += loss.item()


    # --------------------------------------------------------
    # Step 10. Epoch 평균 Loss 계산
    # --------------------------------------------------------

    avg_loss = (
        running_loss
        / len(train_loader)
    )


    # --------------------------------------------------------
    # Step 11. Loss History 저장
    # --------------------------------------------------------

    train_loss_history.append(
        avg_loss
    )


    # --------------------------------------------------------
    # Step 12. Epoch 결과 출력
    # --------------------------------------------------------

    print(
        f"Epoch [{epoch + 1}/{epochs}] "
        f"Loss: {avg_loss:.4f}"
    )


print("===== Training Complete =====")

# =====================================
# Step 1. Test Batch 가져오기
# =====================================

images, labels = next(
    iter(test_loader)
)

print("=== Test Batch ===")

print(
    "Images Shape :",
    images.shape
)

print(
    "Labels Shape :",
    labels.shape
)


# =====================================
# Step 2. Evaluation Mode
# =====================================

model.eval()


# =====================================
# Step 3. CNN Forward
# =====================================

with torch.no_grad():

    images = images.to(device)
    labels = labels.to(device)

    outputs = model(images)


# =====================================
# Step 4. Output 확인
# =====================================

print("\n=== CNN Output ===")

print(
    "Outputs Shape :",
    outputs.shape
)

print(
    "First Image Output :"
)

print(
    outputs[0]
)


# =====================================
# Step 5. Prediction 만들기
# =====================================

predicted = outputs.argmax(
    dim=1
)


# =====================================
# Step 6. Prediction 확인
# =====================================

print("\n=== Prediction ===")

print(
    "Predicted Shape :",
    predicted.shape
)

print(
    "First 10 Predictions :"
)

print(
    predicted[:10]
)