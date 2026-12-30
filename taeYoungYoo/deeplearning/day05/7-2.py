# Mini 실습 ② — out_channels를 변경하면

import torch
import torch.nn as nn


# ============================================================
# 1. SimpleCNN Model 정의
# ============================================================

class SimpleCNN(nn.Module):

    def __init__(
        self,
        out_channels=8,
        num_classes=10
    ):
        super().__init__()

        # ----------------------------------------------------
        # Conv2d
        #
        # Input:
        # [B, 1, 28, 28]
        #
        # Output:
        # [B, out_channels, 28, 28]
        #
        # kernel_size = 3
        # stride = 1
        # padding = 1
        #
        # Height와 Width는 유지되고
        # Channel만 변경됩니다.
        # ----------------------------------------------------
        self.conv = nn.Conv2d(
            in_channels=1,
            out_channels=out_channels,
            kernel_size=3,
            stride=1,
            padding=1
        )

        # ----------------------------------------------------
        # ReLU
        #
        # Shape은 변경하지 않습니다.
        # ----------------------------------------------------
        self.relu = nn.ReLU()

        # ----------------------------------------------------
        # MaxPool2d
        #
        # [B, C, 28, 28]
        #       ↓
        # [B, C, 14, 14]
        #
        # Channel은 유지되고
        # Height / Width만 절반으로 감소합니다.
        # ----------------------------------------------------
        self.pool = nn.MaxPool2d(
            kernel_size=2,
            stride=2
        )

        # ----------------------------------------------------
        # Flatten
        #
        # [B, C, 14, 14]
        #       ↓
        # [B, C × 14 × 14]
        # ----------------------------------------------------
        self.flatten = nn.Flatten(
            start_dim=1
        )

        # ----------------------------------------------------
        # Linear
        #
        # out_channels에 따라 입력 Feature 수가 달라집니다.
        #
        # 8  → 8 × 14 × 14  = 1568
        # 16 → 16 × 14 × 14 = 3136
        # 32 → 32 × 14 × 14 = 6272
        # ----------------------------------------------------
        self.fc = nn.Linear(
            in_features=out_channels * 14 * 14,
            out_features=num_classes
        )

    # ========================================================
    # 2. Forward
    # ========================================================

    def forward(self, x):

        print("Input           :", x.shape)

        x = self.conv(x)

        print(
            "After Conv2d    :",
            x.shape
        )

        x = self.relu(x)

        print(
            "After ReLU      :",
            x.shape
        )

        x = self.pool(x)

        print(
            "After MaxPool2d :",
            x.shape
        )

        x = self.flatten(x)

        print(
            "After Flatten   :",
            x.shape
        )

        x = self.fc(x)

        print(
            "After Linear    :",
            x.shape
        )

        return x


# ============================================================
# 3. Parameter 수 계산 함수
# ============================================================

def count_parameters(model):

    return sum(
        parameter.numel()
        for parameter in model.parameters()
    )


# ============================================================
# 4. 입력 Tensor 준비
# ============================================================

# Batch Size = 1
# Channel = 1
# Height = 28
# Width = 28

x = torch.randn(
    1,
    1,
    28,
    28
)

print()
print("=" * 60)
print("Input Tensor")
print("=" * 60)

print(
    "Input Shape:",
    x.shape
)


# ============================================================
# 5. 실습 1
# out_channels = 8
# ============================================================

print()
print()
print("#" * 60)
print("실습 1 : out_channels = 8")
print("#" * 60)

model_8 = SimpleCNN(
    out_channels=8
)

output_8 = model_8(x)

print()
print("Flatten Size 계산")

flatten_size_8 = (
    8
    * 14
    * 14
)

print(
    "8 × 14 × 14 =",
    flatten_size_8
)

print(
    "Parameter 수:",
    count_parameters(model_8)
)

print(
    "Final Output:",
    output_8.shape
)


# ============================================================
# 6. 실습 2
# out_channels = 16
# ============================================================

print()
print()
print("#" * 60)
print("실습 2 : out_channels = 16")
print("#" * 60)

model_16 = SimpleCNN(
    out_channels=16
)

output_16 = model_16(x)

print()
print("Flatten Size 계산")

flatten_size_16 = (
    16
    * 14
    * 14
)

print(
    "16 × 14 × 14 =",
    flatten_size_16
)

print(
    "Parameter 수:",
    count_parameters(model_16)
)

print(
    "Final Output:",
    output_16.shape
)


# ============================================================
# 7. 실습 3
# out_channels = 32
# ============================================================

print()
print()
print("#" * 60)
print("실습 3 : out_channels = 32")
print("#" * 60)

model_32 = SimpleCNN(
    out_channels=32
)

output_32 = model_32(x)

print()
print("Flatten Size 계산")

flatten_size_32 = (
    32
    * 14
    * 14
)

print(
    "32 × 14 × 14 =",
    flatten_size_32
)

print(
    "Parameter 수:",
    count_parameters(model_32)
)

print(
    "Final Output:",
    output_32.shape
)


# ============================================================
# 8. 세 모델 결과 비교
# ============================================================

print()
print()
print("=" * 60)
print("out_channels 비교")
print("=" * 60)

print(
    """
out_channels = 8

Input
[1, 1, 28, 28]

    ↓ Conv2d

[1, 8, 28, 28]

    ↓ MaxPool2d

[1, 8, 14, 14]

    ↓ Flatten

[1, 1568]

    ↓ Linear

[1, 10]
"""
)

print(
    """
out_channels = 16

Input
[1, 1, 28, 28]

    ↓ Conv2d

[1, 16, 28, 28]

    ↓ MaxPool2d

[1, 16, 14, 14]

    ↓ Flatten

[1, 3136]

    ↓ Linear

[1, 10]
"""
)

print(
    """
out_channels = 32

Input
[1, 1, 28, 28]

    ↓ Conv2d

[1, 32, 28, 28]

    ↓ MaxPool2d

[1, 32, 14, 14]

    ↓ Flatten

[1, 6272]

    ↓ Linear

[1, 10]
"""
)


# ============================================================
# 9. 반복문으로 한 번에 비교
# ============================================================

print()
print()
print("=" * 60)
print("반복문으로 전체 비교")
print("=" * 60)

channel_list = [
    8,
    16,
    32
]

for channels in channel_list:

    print()
    print("-" * 60)

    print(
        f"out_channels = {channels}"
    )

    print("-" * 60)

    model = SimpleCNN(
        out_channels=channels
    )

    output = model(x)

    flatten_size = (
        channels
        * 14
        * 14
    )

    parameter_count = (
        count_parameters(model)
    )

    print()

    print(
        "Flatten Size :",
        flatten_size
    )

    print(
        "Linear       :",
        f"Linear({flatten_size}, 10)"
    )

    print(
        "Parameter 수 :",
        parameter_count
    )

    print(
        "Output Shape :",
        output.shape
    )


# ============================================================
# 10. 결과 요약 표 형태로 출력
# ============================================================

print()
print()
print("=" * 70)
print("실험 결과 요약")
print("=" * 70)

print(
    f"{'Channel':<12}"
    f"{'Flatten':<12}"
    f"{'Linear':<22}"
    f"{'Parameters':<15}"
)

print("-" * 70)

for channels in [8, 16, 32]:

    model = SimpleCNN(
        out_channels=channels
    )

    flatten_size = (
        channels
        * 14
        * 14
    )

    params = count_parameters(
        model
    )

    linear_text = (
        f"{flatten_size} → 10"
    )

    print(
        f"{channels:<12}"
        f"{flatten_size:<12}"
        f"{linear_text:<22}"
        f"{params:<15}"
    )


# ============================================================
# 11. 확장 실습
# out_channels = 64
# ============================================================

print()
print()
print("#" * 60)
print("확장 실습 : out_channels = 64")
print("#" * 60)

model_64 = SimpleCNN(
    out_channels=64
)

output_64 = model_64(x)

flatten_size_64 = (
    64
    * 14
    * 14
)

print()

print(
    "Flatten Size:"
)

print(
    "64 × 14 × 14 =",
    flatten_size_64
)

print(
    "Linear:",
    f"Linear({flatten_size_64}, 10)"
)

print(
    "Parameter 수:",
    count_parameters(model_64)
)

print(
    "Final Output:",
    output_64.shape
)


# ============================================================
# 12. 핵심 정리
# ============================================================

print()
print()
print("=" * 60)
print("핵심 정리")
print("=" * 60)

print(
    """
1. out_channels는 Conv2d가 만드는
   출력 Feature Map의 개수를 결정합니다.


2. out_channels = 8

   [B, 8, 28, 28]
        ↓ Pool
   [B, 8, 14, 14]
        ↓ Flatten
   [B, 1568]


3. out_channels = 16

   [B, 16, 28, 28]
        ↓ Pool
   [B, 16, 14, 14]
        ↓ Flatten
   [B, 3136]


4. out_channels = 32

   [B, 32, 28, 28]
        ↓ Pool
   [B, 32, 14, 14]
        ↓ Flatten
   [B, 6272]


5. 이번 조건에서는
   kernel_size = 3
   stride = 1
   padding = 1

   이므로 Conv2d 이후에도
   Height × Width는 28 × 28로 유지됩니다.


6. out_channels가 증가하면

   Feature Map 증가
        ↓
   Flatten Feature 수 증가
        ↓
   Linear in_features 증가
        ↓
   Parameter 수 증가


7. 따라서 CNN의 앞쪽 구조를 변경하면
   뒤쪽 Linear의 입력 크기도
   반드시 다시 확인해야 합니다.
"""
)