# Mini 실습 ① — Stride를 바꿔보자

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
# 2. stride = 1
# =========================================================

print()
print("=" * 60)
print("2. stride = 1")
print("=" * 60)

conv1 = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=3,
    stride=1,
    padding=0
)

print(conv1)

# Forward
y1 = conv1(x)

print()
print("Input Shape          :", x.shape)
print("stride=1 Output Shape:", y1.shape)

print()
print("예상:")
print("[1, 1, 28, 28]")
print("       ↓")
print("3x3 Kernel")
print("stride = 1")
print("padding = 0")
print("       ↓")
print("[1, 8, 26, 26]")


# =========================================================
# 3. stride = 2
# =========================================================

print()
print("=" * 60)
print("3. stride = 2")
print("=" * 60)

conv2 = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=3,
    stride=2,
    padding=0
)

print(conv2)

# Forward
y2 = conv2(x)

print()
print("Input Shape          :", x.shape)
print("stride=2 Output Shape:", y2.shape)

print()
print("예상:")
print("[1, 1, 28, 28]")
print("       ↓")
print("3x3 Kernel")
print("stride = 2")
print("padding = 0")
print("       ↓")
print("[1, 8, 13, 13]")


# =========================================================
# 4. stride = 1 vs stride = 2 비교
# =========================================================

print()
print("=" * 60)
print("4. stride 비교")
print("=" * 60)

print("stride=1 :", y1.shape)
print("stride=2 :", y2.shape)

print()
print("Height / Width 비교")
print("stride=1 :", y1.shape[2], "x", y1.shape[3])
print("stride=2 :", y2.shape[2], "x", y2.shape[3])

print()
print("Output Channel 비교")
print("stride=1 Channel:", y1.shape[1])
print("stride=2 Channel:", y2.shape[1])


# =========================================================
# 5. Output Size 공식으로 확인
# =========================================================

print()
print("=" * 60)
print("5. Output Size 공식 확인")
print("=" * 60)

input_size = 28
kernel_size = 3
padding = 0

stride1 = 1
output1 = ((input_size + 2 * padding - kernel_size) // stride1) + 1

stride2 = 2
output2 = ((input_size + 2 * padding - kernel_size) // stride2) + 1

print("stride=1 Output Size:", output1)
print("stride=2 Output Size:", output2)

print()
print("공식")
print("Output = floor((Input + 2*Padding - Kernel) / Stride) + 1")


# =========================================================
# 6. 추가 도전 - stride = 3
# =========================================================

print()
print("=" * 60)
print("6. 추가 도전 - stride = 3")
print("=" * 60)

conv3 = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=3,
    stride=3,
    padding=0
)

y3 = conv3(x)

print("Input Shape          :", x.shape)
print("stride=3 Output Shape:", y3.shape)

output3 = ((input_size + 2 * padding - kernel_size) // 3) + 1

print("공식으로 계산한 Output Size:", output3)


# =========================================================
# 7. stride = 1, 2, 3 전체 비교
# =========================================================

print()
print("=" * 60)
print("7. 전체 비교")
print("=" * 60)

print("stride=1 ->", y1.shape)
print("stride=2 ->", y2.shape)
print("stride=3 ->", y3.shape)

print()
print("정리")
print("stride=1 -> 26 x 26")
print("stride=2 -> 13 x 13")
print("stride=3 ->  9 x  9")


# =========================================================
# 8. 반복문으로 한 번에 비교하기
# =========================================================

print()
print("=" * 60)
print("8. 반복문으로 stride 비교")
print("=" * 60)

for stride in [1, 2, 3]:

    conv = nn.Conv2d(
        in_channels=1,
        out_channels=8,
        kernel_size=3,
        stride=stride,
        padding=0
    )

    y = conv(x)

    print(
        f"stride={stride}"
        f" -> Input {list(x.shape)}"
        f" -> Output {list(y.shape)}"
    )


# =========================================================
# 9. 최종 핵심 정리
# =========================================================

print()
print("=" * 60)
print("9. 핵심 정리")
print("=" * 60)

print("""
Stride 증가
    ↓
Kernel 이동 간격 증가
    ↓
계산 위치 감소
    ↓
Output Height / Width 감소
""")

print("주의:")
print("out_channels = 8 이므로 Output Channel은 항상 8입니다.")
print("stride는 주로 Output의 Height / Width에 영향을 줍니다.")