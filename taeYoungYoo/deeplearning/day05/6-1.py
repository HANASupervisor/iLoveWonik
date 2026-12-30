import torch
import torch.nn as nn


# ============================================================
# Mini 실습 ① — Output Channel 바꾸기
#
# 실습 목표
# Conv2d의 out_channels를 변경하면
# Output Tensor의 Channel 수가 어떻게 변하는지 확인한다.
#
# 고정 조건
# kernel_size = 3
# stride      = 1
# padding     = 1
#
# 변경 조건
# out_channels = 8 → 16 → 32
# ============================================================


# ------------------------------------------------------------
# Step 1. Input Tensor 생성
# ------------------------------------------------------------

# Batch Size = 1
# Channel    = 1
# Height     = 28
# Width      = 28

x = torch.randn(1, 1, 28, 28)

print("=" * 60)
print("Step 1. Input Tensor 확인")
print("=" * 60)

print("Input Shape :", x.shape)

print("""
Shape 의미

[N, C, H, W]

N = Batch Size
C = Channel
H = Height
W = Width
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 2. out_channels = 8
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 2. out_channels = 8")
print("=" * 60)

conv_8 = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=3,
    stride=1,
    padding=1
)

out_8 = conv_8(x)

print("Input Shape  :", x.shape)
print("Output Shape :", out_8.shape)

print("""
Shape 변화

[1, 1, 28, 28]
        ↓
     Conv2d
 out_channels=8
        ↓
[1, 8, 28, 28]
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 3. out_channels = 16
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 3. out_channels = 16")
print("=" * 60)

conv_16 = nn.Conv2d(
    in_channels=1,
    out_channels=16,
    kernel_size=3,
    stride=1,
    padding=1
)

out_16 = conv_16(x)

print("Input Shape  :", x.shape)
print("Output Shape :", out_16.shape)

print("""
Shape 변화

[1, 1, 28, 28]
        ↓
     Conv2d
out_channels=16
        ↓
[1, 16, 28, 28]
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 4. out_channels = 32
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 4. out_channels = 32")
print("=" * 60)

conv_32 = nn.Conv2d(
    in_channels=1,
    out_channels=32,
    kernel_size=3,
    stride=1,
    padding=1
)

out_32 = conv_32(x)

print("Input Shape  :", x.shape)
print("Output Shape :", out_32.shape)

print("""
Shape 변화

[1, 1, 28, 28]
        ↓
     Conv2d
out_channels=32
        ↓
[1, 32, 28, 28]
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 5. 세 가지 결과 비교
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 5. Output Channel 결과 비교")
print("=" * 60)

print(
    f"out_channels= 8  -> {out_8.shape}"
)

print(
    f"out_channels=16  -> {out_16.shape}"
)

print(
    f"out_channels=32  -> {out_32.shape}"
)

print("""
결과 정리

out_channels = 8
→ [1, 8, 28, 28]

out_channels = 16
→ [1, 16, 28, 28]

out_channels = 32
→ [1, 32, 28, 28]
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 6. 반복문을 사용하여 한 번에 비교
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 6. 반복문으로 한 번에 비교")
print("=" * 60)

channels_list = [
    8,
    16,
    32
]

for channels in channels_list:

    conv = nn.Conv2d(
        in_channels=1,
        out_channels=channels,
        kernel_size=3,
        stride=1,
        padding=1
    )

    out = conv(x)

    print(
        f"out_channels={channels:2d}"
        f" -> {out.shape}"
    )

print("-" * 60)


# ------------------------------------------------------------
# Step 7. Feature Map 직접 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 7. Feature Map 확인")
print("=" * 60)

# out_channels=32의 결과 사용
output = out_32

print(
    "전체 Output Shape :",
    output.shape
)

# 첫 번째 Batch의
# 첫 번째 Feature Map
feature_map_1 = output[0, 0]

print(
    "첫 번째 Feature Map Shape :",
    feature_map_1.shape
)

# 두 번째 Feature Map
feature_map_2 = output[0, 1]

print(
    "두 번째 Feature Map Shape :",
    feature_map_2.shape
)

# 마지막 Feature Map
feature_map_32 = output[0, 31]

print(
    "32번째 Feature Map Shape :",
    feature_map_32.shape
)

print("""
out_channels = 32

Output Tensor
[1, 32, 28, 28]

의 의미

Batch = 1
Feature Map = 32개
각 Feature Map 크기 = 28 × 28
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 8. Output Tensor의 각 차원 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 8. Output Tensor Shape 분석")
print("=" * 60)

batch_size = output.shape[0]
channel_size = output.shape[1]
height = output.shape[2]
width = output.shape[3]

print("Batch Size     :", batch_size)
print("Output Channel :", channel_size)
print("Height         :", height)
print("Width          :", width)

print("-" * 60)


# ------------------------------------------------------------
# Step 9. 추가 실습
# out_channels = 4, 12, 64
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 9. 추가 실습")
print("=" * 60)

extra_channels = [
    4,
    12,
    64
]

for channels in extra_channels:

    conv = nn.Conv2d(
        in_channels=1,
        out_channels=channels,
        kernel_size=3,
        stride=1,
        padding=1
    )

    out = conv(x)

    print(
        f"out_channels={channels:2d}"
        f" -> {out.shape}"
    )

print("-" * 60)


# ------------------------------------------------------------
# Step 10. 최종 결과 정리
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 10. 최종 정리")
print("=" * 60)

print("""
Input Shape

[1, 1, 28, 28]


out_channels = 8

[1, 1, 28, 28]
        ↓
[1, 8, 28, 28]


out_channels = 16

[1, 1, 28, 28]
        ↓
[1, 16, 28, 28]


out_channels = 32

[1, 1, 28, 28]
        ↓
[1, 32, 28, 28]


핵심

1. out_channels는
   Output Feature Map의 개수를 결정한다.

2. out_channels를 변경하면
   Output Tensor의 Channel 수가 변경된다.

3. 이번 실습에서는
   kernel_size=3
   stride=1
   padding=1
   을 고정했기 때문에

   Height와 Width는
   28 × 28로 유지된다.
""")

print("=" * 60)
print("Mini 실습 ① 완료")
print("=" * 60)