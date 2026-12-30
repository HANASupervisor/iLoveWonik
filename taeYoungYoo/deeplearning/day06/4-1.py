# Mini 실습 — Forward 내부 Shape 직접 추적하기

import torch
import torch.nn as nn


# =========================
# 1. Dummy Batch
# =========================

x = torch.randn(
    64,
    1,
    28,
    28
)


# =========================
# 2. CNN Model
# =========================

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


# =========================
# 3. Layer별 Shape 추적
# =========================

print("=== CNN Forward Shape ===")
print()

print(
    "Input".ljust(12),
    x.shape
)

for layer in model:

    x = layer(x)

    print(
        layer.__class__.__name__.ljust(12),
        x.shape
    )

