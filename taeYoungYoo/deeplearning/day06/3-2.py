# Mini 실습 ② — Dummy Image를 넣어보자

import torch
import torch.nn as nn


# =========================
# 1. CNN Model
# =========================

model = nn.Sequential(

    # CNN Block 1
    nn.Conv2d(
        in_channels=1,
        out_channels=16,
        kernel_size=3,
        padding=1
    ),
    nn.ReLU(),
    nn.MaxPool2d(2),

    # CNN Block 2
    nn.Conv2d(
        in_channels=16,
        out_channels=32,
        kernel_size=3,
        padding=1
    ),
    nn.ReLU(),
    nn.MaxPool2d(2),

    # Classification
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


# =========================
# 2. Model 확인
# =========================

print(model)


# =========================
# 3. Dummy Image 생성
# =========================

x = torch.randn(
    64,
    1,
    28,
    28
)

print("Input Shape :", x.shape)


# =========================
# 4. Forward
# =========================

output = model(x)


# =========================
# 5. Output 확인
# =========================

print("Output Shape :", output.shape)


# =========================
# 6. 첫 Sample Output
# =========================

print("First Sample Output :")
print(output[0])

print(
    "First Sample Output Shape :",
    output[0].shape
)