# Mini 실습 ② — 일부러 Shape Error를 만들어보자

import torch
import torch.nn as nn


# ============================================================
# 1. Dummy Batch 준비
# ============================================================

x = torch.randn(
    64,
    1,
    28,
    28
)

print("=" * 60)
print("1. Input Shape")
print("=" * 60)

print("Input Shape :", x.shape)

# 예상
# torch.Size([64, 1, 28, 28])


# ============================================================
# 2. 정상 CNN Model
# ============================================================

model = nn.Sequential(

    # -------------------------
    # CNN Block 1
    # -------------------------
    nn.Conv2d(
        in_channels=1,
        out_channels=16,
        kernel_size=3,
        padding=1
    ),

    nn.ReLU(),

    nn.MaxPool2d(
        kernel_size=2
    ),

    # -------------------------
    # CNN Block 2
    # -------------------------
    nn.Conv2d(
        in_channels=16,
        out_channels=32,
        kernel_size=3,
        padding=1
    ),

    nn.ReLU(),

    nn.MaxPool2d(
        kernel_size=2
    ),

    # -------------------------
    # Flatten
    # -------------------------
    nn.Flatten(),

    # -------------------------
    # Fully Connected
    # -------------------------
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


# ============================================================
# 3. 정상 Model Forward 확인
# ============================================================

print()
print("=" * 60)
print("2. 정상 Model Forward")
print("=" * 60)

normal_output = model(x)

print("Input Shape  :", x.shape)
print("Output Shape :", normal_output.shape)

# 예상 결과
#
# Input Shape  : torch.Size([64, 1, 28, 28])
# Output Shape : torch.Size([64, 10])


# ============================================================
# 4. 정상 Model의 Layer별 Shape 추적
# ============================================================

print()
print("=" * 60)
print("3. 정상 Model Layer별 Shape")
print("=" * 60)

normal_x = x

print(
    "Input".ljust(15),
    normal_x.shape
)

for layer in model:

    normal_x = layer(normal_x)

    print(
        layer.__class__.__name__.ljust(15),
        normal_x.shape
    )


# 예상 결과
#
# Input           torch.Size([64, 1, 28, 28])
# Conv2d          torch.Size([64, 16, 28, 28])
# ReLU            torch.Size([64, 16, 28, 28])
# MaxPool2d       torch.Size([64, 16, 14, 14])
# Conv2d          torch.Size([64, 32, 14, 14])
# ReLU            torch.Size([64, 32, 14, 14])
# MaxPool2d       torch.Size([64, 32, 7, 7])
# Flatten         torch.Size([64, 1568])
# Linear          torch.Size([64, 128])
# ReLU            torch.Size([64, 128])
# Linear          torch.Size([64, 10])


# ============================================================
# 5. 일부러 잘못된 CNN Model 만들기
# ============================================================

bad_model = nn.Sequential(

    # -------------------------
    # CNN Block 1
    # -------------------------
    nn.Conv2d(
        in_channels=1,
        out_channels=16,
        kernel_size=3,
        padding=1
    ),

    nn.ReLU(),

    nn.MaxPool2d(
        kernel_size=2
    ),

    # -------------------------
    # CNN Block 2
    # -------------------------
    nn.Conv2d(
        in_channels=16,
        out_channels=32,
        kernel_size=3,
        padding=1
    ),

    nn.ReLU(),

    nn.MaxPool2d(
        kernel_size=2
    ),

    # -------------------------
    # Flatten
    # -------------------------
    nn.Flatten(),

    # -------------------------
    # 일부러 잘못 설정
    # 실제 입력 Feature = 1568
    # 현재 설정 = 1000
    # -------------------------
    nn.Linear(
        1000,
        128
    ),

    nn.ReLU(),

    nn.Linear(
        128,
        10
    )
)


# ============================================================
# 6. 잘못된 Model 실행
# ============================================================

print()
print("=" * 60)
print("4. Shape Error 발생시키기")
print("=" * 60)

try:

    bad_output = bad_model(x)

    print(
        "Output Shape :",
        bad_output.shape
    )

except RuntimeError as e:

    print("Shape Error 발생!")
    print()

    print("Error Message:")
    print(e)


# 대표적인 Error 형태
#
# RuntimeError:
# mat1 and mat2 shapes cannot be multiplied
#
# PyTorch 버전 등에 따라
# Error 메시지에 표시되는 숫자 표현은 조금 다를 수 있습니다.


# ============================================================
# 7. 어느 Layer에서 Error가 발생하는지 추적
# ============================================================

print()
print("=" * 60)
print("5. Layer별 Shape 추적")
print("=" * 60)

debug_x = x

print(
    "Input".ljust(15),
    debug_x.shape
)

for layer in bad_model:

    try:

        debug_x = layer(debug_x)

        print(
            layer.__class__.__name__.ljust(15),
            debug_x.shape
        )

    except RuntimeError as e:

        print()
        print("-" * 60)

        print(
            "Error Layer :",
            layer.__class__.__name__
        )

        print(
            "Error 발생 직전 Input Shape :",
            debug_x.shape
        )

        print()

        print(
            "Error Message :"
        )

        print(e)

        print("-" * 60)

        break


# 예상 흐름
#
# Input           [64, 1, 28, 28]
# Conv2d          [64, 16, 28, 28]
# ReLU            [64, 16, 28, 28]
# MaxPool2d       [64, 16, 14, 14]
# Conv2d          [64, 32, 14, 14]
# ReLU            [64, 32, 14, 14]
# MaxPool2d       [64, 32, 7, 7]
# Flatten         [64, 1568]
#
# Linear에서 Error


# ============================================================
# 8. Flatten Feature 수 직접 계산
# ============================================================

print()
print("=" * 60)
print("6. Flatten Feature 수 계산")
print("=" * 60)

channel = 32
height = 7
width = 7

features = (
    channel
    * height
    * width
)

print(
    "Channel :", channel
)

print(
    "Height  :", height
)

print(
    "Width   :", width
)

print()

print(
    "Feature 계산 :",
    f"{channel} × {height} × {width}"
)

print(
    "Flatten Feature 수 :",
    features
)


# 예상 결과
#
# 32 × 7 × 7
# = 1568


# ============================================================
# 9. 잘못된 Linear와 실제 Shape 비교
# ============================================================

print()
print("=" * 60)
print("7. Shape 비교")
print("=" * 60)

actual_features = 1568
wrong_in_features = 1000

print(
    "실제 Flatten Feature :",
    actual_features
)

print(
    "Linear가 기대하는 Feature :",
    wrong_in_features
)

print()

print(
    "일치 여부 :",
    actual_features == wrong_in_features
)


# 예상
#
# 실제 Flatten Feature : 1568
# Linear가 기대하는 Feature : 1000
# 일치 여부 : False


# ============================================================
# 10. 수정된 CNN Model
# ============================================================

fixed_model = nn.Sequential(

    # -------------------------
    # CNN Block 1
    # -------------------------
    nn.Conv2d(
        1,
        16,
        kernel_size=3,
        padding=1
    ),

    nn.ReLU(),

    nn.MaxPool2d(2),

    # -------------------------
    # CNN Block 2
    # -------------------------
    nn.Conv2d(
        16,
        32,
        kernel_size=3,
        padding=1
    ),

    nn.ReLU(),

    nn.MaxPool2d(2),

    # -------------------------
    # Flatten
    # -------------------------
    nn.Flatten(),

    # -------------------------
    # 수정된 Linear
    # 1000 → 1568
    # -------------------------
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


# ============================================================
# 11. 수정된 Model 다시 실행
# ============================================================

print()
print("=" * 60)
print("8. 수정된 Model Forward")
print("=" * 60)

fixed_output = fixed_model(x)

print(
    "Input Shape :",
    x.shape
)

print(
    "Output Shape:",
    fixed_output.shape
)


# 예상 결과
#
# Input Shape : torch.Size([64, 1, 28, 28])
# Output Shape: torch.Size([64, 10])


# ============================================================
# 12. 수정된 Model Layer별 Shape 최종 확인
# ============================================================

print()
print("=" * 60)
print("9. 수정 후 Layer별 Shape")
print("=" * 60)

fixed_x = x

print(
    "Input".ljust(15),
    fixed_x.shape
)

for layer in fixed_model:

    fixed_x = layer(fixed_x)

    print(
        layer.__class__.__name__.ljust(15),
        fixed_x.shape
    )


# ============================================================
# 13. 최종 정리
# ============================================================

print()
print("=" * 60)
print("10. 실습 정리")
print("=" * 60)

print(
    """
Shape Error 해결 순서

1. Error Message 확인
2. Input Shape 확인
3. Conv Output Shape 확인
4. Pool Output Shape 확인
5. Flatten 직전 Shape 확인
6. C × H × W 계산
7. Flatten 이후 Shape 확인
8. Linear in_features와 비교
9. 잘못된 값 수정
10. 다시 Forward 실행
"""
)