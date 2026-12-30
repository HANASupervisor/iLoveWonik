# Mini 실습 ④ — 전체 Test Accuracy 계산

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
        # ------------/opt/anaconda3/envs/PythonDapp/bin/python /Users/kangwuk/PycharmProjects/PythonProject1/Deeplearning/Day8/6/6-2.py
        # Device: mps
        # Train Dataset: 60000
        # Test Dataset : 10000
        # Train Batch 수: 938
        #
        # ===== CNN Model =====
        # CNN(
        #   (conv1): Conv2d(1, 16, kernel_size=(3, 3), stride=(1, 1), padding=(1, 1))
        #   (relu1): ReLU()
        #   (pool1): MaxPool2d(kernel_size=2, stride=2, padding=0, dilation=1, ceil_mode=False)
        #   (conv2): Conv2d(16, 32, kernel_size=(3, 3), stride=(1, 1), padding=(1, 1))
        #   (relu2): ReLU()
        #   (pool2): MaxPool2d(kernel_size=2, stride=2, padding=0, dilation=1, ceil_mode=False)
        #   (fc): Linear(in_features=1568, out_features=10, bias=True)
        # )
        #
        # ===== Training Start =====
        # Epoch [1/5] Loss: 0.5256
        # Epoch [2/5] Loss: 0.3458
        # Epoch [3/5] Loss: 0.3076
        # Epoch [4/5] Loss: 0.2843
        # Epoch [5/5] Loss: 0.2663
        # ===== Training Complete =====
        # === Test Batch ===
        # Images Shape : torch.Size([64, 1, 28, 28])
        # Labels Shape : torch.Size([64])
        # Traceback (most recent call last):
        #   File "/Users/kangwuk/PycharmProjects/PythonProject1/Deeplearning/Day8/6/6-2.py", line 357, in <module>
        #     outputs = model(images)
        #               ^^^^^^^^^^^^^
        #   File "/opt/anaconda3/envs/PythonDapp/lib/python3.12/site-packages/torch/nn/modules/module.py", line 1783, in _wrapped_call_impl
        #     return self._call_impl(*args, **kwargs)
        #            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        #   File "/opt/anaconda3/envs/PythonDapp/lib/python3.12/site-packages/torch/nn/modules/module.py", line 1794, in _call_impl
        #     return forward_call(*args, **kwargs)
        #            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        #   File "/Users/kangwuk/PycharmProjects/PythonProject1/Deeplearning/Day8/6/6-2.py", line 136, in forward
        #     x = self.conv1(x)
        #         ^^^^^^^^^^^^^
        #   File "/opt/anaconda3/envs/PythonDapp/lib/python3.12/site-packages/torch/nn/modules/module.py", line 1783, in _wrapped_call_impl
        #     return self._call_impl(*args, **kwargs)
        #            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        #   File "/opt/anaconda3/envs/PythonDapp/lib/python3.12/site-packages/torch/nn/modules/module.py", line 1794, in _call_impl
        #     return forward_call(*args, **kwargs)
        #            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        #   File "/opt/anaconda3/envs/PythonDapp/lib/python3.12/site-packages/torch/nn/modules/conv.py", line 565, in forward
        #     return self._conv_forward(input, self.weight, self.bias)
        #            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        #   File "/opt/anaconda3/envs/PythonDapp/lib/python3.12/site-packages/torch/nn/modules/conv.py", line 560, in _conv_forward
        #     return F.conv2d(
        #            ^^^^^^^^^
        # RuntimeError: Mismatched Tensor types in NNPack convolutionOutput
        #
        # Process finished with exit code 1----------------------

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
# Step 1. Evaluation Mode
# =====================================

model.eval()


# =====================================
# Step 2. Count 초기화
# =====================================

correct = 0
total = 0


# =====================================
# Step 3. 전체 Test Dataset 평가
# =====================================

with torch.no_grad():

    for images, labels in test_loader:

        # -----------------------------
        # 1. Forward
        # -----------------------------

        images = images.to(device)
        labels = labels.to(device)

        outputs = model(images)


        # -----------------------------
        # 2. Prediction
        # -----------------------------

        predicted = outputs.argmax(
            dim=1
        )


        # -----------------------------
        # 3. 전체 Sample 수 누적
        # -----------------------------

        total += labels.size(0)


        # -----------------------------
        # 4. 맞은 개수 누적
        # -----------------------------

        correct += (
            predicted == labels
        ).sum().item()


# =====================================
# Step 4. Accuracy 계산
# =====================================

accuracy = (
    correct / total * 100
)


# =====================================
# Step 5. 결과 출력
# =====================================

print(
    "Correct :",
    correct
)

print(
    "Total   :",
    total
)

print(
    f"Test Accuracy : "
    f"{accuracy:.2f}%"
)