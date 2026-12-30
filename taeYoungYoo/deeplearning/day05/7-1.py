# Mini 실습 ① — Forward 내부 Shape 출력하기

import torch
import torch.nn as nn


# ============================================================
# 1. Simple CNN Model 정의
# ============================================================

class SimpleCNN(nn.Module):

    def __init__(self, num_classes=10):
        super().__init__()

        # ----------------------------------------------------
        # Conv2d
        # Input  : [B, 1, 28, 28]
        # Output : [B, 8, 28, 28]
        #
        # kernel_size = 3
        # stride      = 1 (default)
        # padding     = 1
        #
        # 따라서 Height, Width는 유지되고
        # Channel만 1 → 8로 변경
        # ----------------------------------------------------
        self.conv = nn.Conv2d(
            in_channels=1,
            out_channels=8,
            kernel_size=3,
            stride=1,
            padding=1
        )

        # ----------------------------------------------------
        # ReLU
        # Shape은 변경하지 않고
        # 음수 값을 0으로 변경
        # ----------------------------------------------------
        self.relu = nn.ReLU()

        # ----------------------------------------------------
        # MaxPool2d
        #
        # [B, 8, 28, 28]
        #        ↓
        # [B, 8, 14, 14]
        #
        # Channel은 그대로 유지
        # Height, Width만 절반으로 감소
        # ----------------------------------------------------
        self.pool = nn.MaxPool2d(
            kernel_size=2,
            stride=2
        )

        # ----------------------------------------------------
        # Flatten
        #
        # [B, 8, 14, 14]
        #        ↓
        # [B, 1568]
        #
        # 8 × 14 × 14 = 1568
        # ----------------------------------------------------
        self.flatten = nn.Flatten(
            start_dim=1
        )

        # ----------------------------------------------------
        # Linear
        #
        # 1568개의 Feature
        #        ↓
        # MNIST 10개 Class Score
        # ----------------------------------------------------
        self.fc = nn.Linear(
            in_features=8 * 14 * 14,
            out_features=num_classes
        )

    # ========================================================
    # 2. Forward
    # ========================================================

    def forward(self, x):

        print()
        print("=" * 60)
        print("CNN Forward Shape 확인")
        print("=" * 60)

        # Input
        print(
            "[1] Input           :",
            x.shape
        )

        # Conv2d
        x = self.conv(x)

        print(
            "[2] After Conv2d    :",
            x.shape
        )

        # ReLU
        x = self.relu(x)

        print(
            "[3] After ReLU      :",
            x.shape
        )

        # MaxPool2d
        x = self.pool(x)

        print(
            "[4] After MaxPool2d :",
            x.shape
        )

        # Flatten
        x = self.flatten(x)

        print(
            "[5] After Flatten   :",
            x.shape
        )

        # Linear
        x = self.fc(x)

        print(
            "[6] After Linear    :",
            x.shape
        )

        print("=" * 60)

        return x


# ============================================================
# 3. Model 생성
# ============================================================

model = SimpleCNN()

print()
print("Model Structure")
print("-" * 60)
print(model)


# ============================================================
# 4. 첫 번째 실습
# Batch Size = 1
# ============================================================

print()
print()
print("#" * 60)
print("실습 1 : Batch Size = 1")
print("#" * 60)

# MNIST와 같은 형태의 Dummy Image 생성
#
# [Batch, Channel, Height, Width]
# [1,     1,       28,     28]

x = torch.randn(
    1,
    1,
    28,
    28
)

print()
print("Input Tensor Shape:")
print(x.shape)


# ============================================================
# 5. Model 실행
# ============================================================

output = model(x)


# ============================================================
# 6. Final Output 확인
# ============================================================

print()
print("Final Output Shape")
print("-" * 60)
print(output.shape)


# ============================================================
# 7. Shape 변화 정리
# ============================================================

print()
print("전체 Shape 변화")
print("-" * 60)

print(
    """
Input
[1, 1, 28, 28]

        ↓ Conv2d

[1, 8, 28, 28]

        ↓ ReLU

[1, 8, 28, 28]

        ↓ MaxPool2d

[1, 8, 14, 14]

        ↓ Flatten

[1, 1568]

        ↓ Linear

[1, 10]
"""
)


# ============================================================
# 8. Flatten 계산 확인
# ============================================================

channel = 8
height = 14
width = 14

flatten_size = (
    channel
    * height
    * width
)

print("Flatten Size 계산")
print("-" * 60)

print(
    f"{channel} × {height} × {width}"
    f" = {flatten_size}"
)


# ============================================================
# 9. 두 번째 실습
# Batch Size = 4
# ============================================================

print()
print()
print("#" * 60)
print("실습 2 : Batch Size = 4")
print("#" * 60)

x_batch = torch.randn(
    4,
    1,
    28,
    28
)

print()
print("Input Tensor Shape:")
print(x_batch.shape)

output_batch = model(
    x_batch
)

print()
print("Final Output Shape")
print("-" * 60)

print(
    output_batch.shape
)


# ============================================================
# 10. Batch Size 비교
# ============================================================

print()
print("Batch Size 비교")
print("-" * 60)

print(
    """
Batch Size = 1

Input
[1, 1, 28, 28]

        ↓

Output
[1, 10]


Batch Size = 4

Input
[4, 1, 28, 28]

        ↓

Output
[4, 10]
"""
)

