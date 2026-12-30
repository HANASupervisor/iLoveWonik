# Mini 실습 ② — Padding을 넣어보자

import torch
import torch.nn as nn


# =========================================================
# 1. 기본 Input 만들기
# =========================================================

# Batch Size = 1
# Channel = 1
# Height = 28
# Width = 28

x = torch.randn(1, 1, 28, 28)

print("=" * 60)
print("1. Input Shape 확인")
print("=" * 60)

print("Input Shape:", x.shape)

print()
print("[N, C, H, W]")
print("N =", x.shape[0], "-> Batch Size")
print("C =", x.shape[1], "-> Channel")
print("H =", x.shape[2], "-> Height")
print("W =", x.shape[3], "-> Width")


# =========================================================
# 2. padding = 0
# =========================================================

print()
print("=" * 60)
print("2. padding = 0")
print("=" * 60)

conv0 = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=3,
    stride=1,
    padding=0
)

print(conv0)

# Forward
y0 = conv0(x)

print()
print("Input Shape           :", x.shape)
print("padding=0 Output Shape:", y0.shape)

print()
print("예상")
print("[1, 1, 28, 28]")
print("       ↓")
print("3x3 Kernel")
print("stride  = 1")
print("padding = 0")
print("       ↓")
print("[1, 8, 26, 26]")


# =========================================================
# 3. padding = 1
# =========================================================

print()
print("=" * 60)
print("3. padding = 1")
print("=" * 60)

conv1 = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=3,
    stride=1,
    padding=1
)

print(conv1)

# Forward
y1 = conv1(x)

print()
print("Input Shape           :", x.shape)
print("padding=1 Output Shape:", y1.shape)

print()
print("예상")
print("[1, 1, 28, 28]")
print("       ↓")
print("Padding = 1")
print("       ↓")
print("3x3 Kernel")
print("stride = 1")
print("       ↓")
print("[1, 8, 28, 28]")


# =========================================================
# 4. padding = 0 vs padding = 1 비교
# =========================================================

print()
print("=" * 60)
print("4. padding 비교")
print("=" * 60)

print("padding=0 :", y0.shape)
print("padding=1 :", y1.shape)

print()
print("Height / Width 비교")
print("padding=0 :", y0.shape[2], "x", y0.shape[3])
print("padding=1 :", y1.shape[2], "x", y1.shape[3])

print()
print("Output Channel 비교")
print("padding=0 Channel:", y0.shape[1])
print("padding=1 Channel:", y1.shape[1])


# =========================================================
# 5. Output Size 공식으로 확인
# =========================================================

print()
print("=" * 60)
print("5. Output Size 공식 확인")
print("=" * 60)

input_size = 28
kernel_size = 3
stride = 1

padding0 = 0
output0 = (
    (input_size + 2 * padding0 - kernel_size)
    // stride
) + 1

padding1 = 1
output1 = (
    (input_size + 2 * padding1 - kernel_size)
    // stride
) + 1

print("padding=0 Output Size:", output0)
print("padding=1 Output Size:", output1)

print()
print("공식")
print(
    "Output = "
    "floor((Input + 2*Padding - Kernel) / Stride) + 1"
)


# =========================================================
# 6. padding = 1의 의미 간단히 확인
# =========================================================

print()
print("=" * 60)
print("6. padding = 1의 의미")
print("=" * 60)

print("""
padding = 1

이미지의
위 / 아래 / 왼쪽 / 오른쪽에
1칸씩 Padding 영역을 추가합니다.

PyTorch Conv2d의 기본 padding_mode='zeros'에서는
이 영역을 0으로 채웁니다.
""")


# =========================================================
# 7. 추가 도전 - padding = 2
# =========================================================

print()
print("=" * 60)
print("7. 추가 도전 - padding = 2")
print("=" * 60)

conv2 = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=3,
    stride=1,
    padding=2
)

y2 = conv2(x)

print("Input Shape           :", x.shape)
print("padding=2 Output Shape:", y2.shape)

padding2 = 2
output2 = (
    (input_size + 2 * padding2 - kernel_size)
    // stride
) + 1

print("공식으로 계산한 Output Size:", output2)


# =========================================================
# 8. padding = 0, 1, 2 전체 비교
# =========================================================

print()
print("=" * 60)
print("8. 전체 비교")
print("=" * 60)

print("padding=0 ->", y0.shape)
print("padding=1 ->", y1.shape)
print("padding=2 ->", y2.shape)

print()
print("공간 크기 정리")
print("padding=0 -> 26 x 26")
print("padding=1 -> 28 x 28")
print("padding=2 -> 30 x 30")


# =========================================================
# 9. 반복문으로 한 번에 비교하기
# =========================================================

print()
print("=" * 60)
print("9. 반복문으로 padding 비교")
print("=" * 60)

for padding in [0, 1, 2]:

    conv = nn.Conv2d(
        in_channels=1,
        out_channels=8,
        kernel_size=3,
        stride=1,
        padding=padding
    )

    y = conv(x)

    print(
        f"padding={padding}"
        f" -> Input {list(x.shape)}"
        f" -> Output {list(y.shape)}"
    )


# =========================================================
# 10. Channel과 Height / Width 구분
# =========================================================

print()
print("=" * 60)
print("10. Channel과 Height / Width 구분")
print("=" * 60)

print("""
out_channels = 8
      ↓
Output Channel 결정


padding
      ↓
Output Height / Width에 영향
""")

print("padding=0 Channel:", y0.shape[1])
print("padding=1 Channel:", y1.shape[1])
print("padding=2 Channel:", y2.shape[1])


# =========================================================
# 11. 최종 핵심 정리
# =========================================================

print()
print("=" * 60)
print("11. 핵심 정리")
print("=" * 60)

print("""
padding = 0
28 x 28
   ↓
26 x 26


padding = 1
28 x 28
   ↓
28 x 28


padding = 2
28 x 28
   ↓
30 x 30
""")

print("""
Padding 증가
      ↓
가장자리에 추가 영역 증가
      ↓
Kernel이 계산할 수 있는 위치 증가
      ↓
Output Height / Width 조절
""")

print(
    "주의: padding=1이면 항상 크기가 유지되는 것은 아닙니다."
)

print(
    "kernel_size=3, stride=1, padding=1 조건에서 "
    "28 x 28 크기가 유지됩니다."
)