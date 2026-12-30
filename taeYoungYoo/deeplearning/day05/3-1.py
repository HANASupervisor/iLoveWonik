# ============================================================
# Mini 실습: Shape을 읽어보자
# ============================================================

import torch
import torch.nn as nn


# ------------------------------------------------------------
# 1. 기본 Tensor Shape 읽기
# ------------------------------------------------------------

print("=" * 60)
print("Step 1. 기본 Tensor Shape 읽기")
print("=" * 60)

x1 = torch.randn(32, 1, 28, 28)

print("Tensor Shape :", x1.shape)

print("\nShape 해석")
print("Batch   :", x1.shape[0])
print("Channel :", x1.shape[1])
print("Height  :", x1.shape[2])
print("Width   :", x1.shape[3])

print("\n한 문장으로 읽기")
print("→ 28 x 28 크기의 흑백 이미지 32장이 하나의 Batch에 들어 있습니다.")


# ------------------------------------------------------------
# 2. MNIST Batch Shape 읽기
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 2. MNIST Batch Shape 읽기")
print("=" * 60)

x_mnist = torch.randn(64, 1, 28, 28)

print("MNIST Batch Shape :", x_mnist.shape)

print("\nShape 해석")
print("Batch   :", x_mnist.shape[0])
print("Channel :", x_mnist.shape[1])
print("Height  :", x_mnist.shape[2])
print("Width   :", x_mnist.shape[3])

print("\nMNIST는 Grayscale 이미지입니다.")
print("→ Input Channel = 1")


# ------------------------------------------------------------
# 3. RGB 이미지와 비교하기
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 3. RGB 이미지와 비교하기")
print("=" * 60)

x_rgb = torch.randn(64, 3, 224, 224)

print("RGB Batch Shape :", x_rgb.shape)

print("\nShape 해석")
print("Batch   :", x_rgb.shape[0])
print("Channel :", x_rgb.shape[1])
print("Height  :", x_rgb.shape[2])
print("Width   :", x_rgb.shape[3])

print("\n비교")
print("MNIST Input Channel :", x_mnist.shape[1])
print("RGB   Input Channel :", x_rgb.shape[1])

print("\n정리")
print("MNIST : Grayscale → Channel = 1")
print("RGB   : R, G, B   → Channel = 3")


# ------------------------------------------------------------
# 4. Feature Map Shape 읽기
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 4. Feature Map Shape 읽기")
print("=" * 60)

feature_map = torch.randn(64, 8, 28, 28)

print("Feature Map Shape :", feature_map.shape)

print("\nShape 해석")
print("Batch        :", feature_map.shape[0])
print("Output Channel:", feature_map.shape[1])
print("Height       :", feature_map.shape[2])
print("Width        :", feature_map.shape[3])

print("\n핵심")
print("Output Channel =", feature_map.shape[1])
print("Feature Map 수 =", feature_map.shape[1])

print("\n→ 각 Sample마다 8개의 Feature Map이 존재합니다.")


# ------------------------------------------------------------
# 5. Conv2d 코드와 Shape 연결하기
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 5. Conv2d 코드와 Shape 연결하기")
print("=" * 60)

conv = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=3
)

print(conv)

print("\nConv2d 의미")
print("in_channels  = 1")
print("out_channels = 8")
print("kernel_size  = 3 x 3")

print("\n핵심")
print("Input Channel  : 1")
print("Output Channel : 8")
print("Feature Map 수 : 8")


# ------------------------------------------------------------
# 6. 실제 입력 Tensor 준비
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 6. 실제 입력 Tensor Shape 확인")
print("=" * 60)

x = torch.randn(64, 1, 28, 28)

print("Input Shape :", x.shape)

print("\nShape 해석")
print("64 = Batch")
print("1  = Channel")
print("28 = Height")
print("28 = Width")


# ------------------------------------------------------------
# 7. Conv2d 적용하기
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 7. Conv2d 적용하기")
print("=" * 60)

conv8 = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=3
)

out8 = conv8(x)

print("Input Shape  :", x.shape)
print("Output Shape :", out8.shape)

print("\nShape 변화")
print("[64, 1, 28, 28]")
print("        ↓")
print(" nn.Conv2d(1, 8, 3)")
print("        ↓")
print("[64, 8, 26, 26]")

print("\n핵심")
print("Channel : 1 → 8")
print("Height  : 28 → 26")
print("Width   : 28 → 26")

print("\n※ Part 3에서는 Channel 변화에 집중합니다.")
print("※ 28 → 26이 되는 이유는 Part 4의 Stride와 Padding에서 자세히 다룹니다.")


# ------------------------------------------------------------
# 8. out_channels를 8 → 16으로 변경하기
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 8. out_channels를 8 → 16으로 변경")
print("=" * 60)

conv16 = nn.Conv2d(
    in_channels=1,
    out_channels=16,
    kernel_size=3
)

out16 = conv16(x)

print("out_channels = 8")
print("Output Shape :", out8.shape)

print("\nout_channels = 16")
print("Output Shape :", out16.shape)

print("\n비교")
print("[64, 8, 26, 26]")
print("        ↓")
print("[64, 16, 26, 26]")

print("\n핵심 변화")
print("Kernel 수        : 8 → 16")
print("Feature Map 수   : 8 → 16")
print("Output Channel   : 8 → 16")


# ------------------------------------------------------------
# 9. 교육생 개별 문제
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 9. 교육생 개별 문제")
print("=" * 60)

print("\n문제 1")
shape1 = [32, 1, 28, 28]
print("Shape :", shape1)

print("정답")
print("Batch   =", shape1[0])
print("Channel =", shape1[1])
print("Height  =", shape1[2])
print("Width   =", shape1[3])


print("\n문제 2")
shape2 = [64, 8, 28, 28]
print("Shape :", shape2)
print("Feature Map 수 =", shape2[1])


print("\n문제 3")
test_conv = nn.Conv2d(
    in_channels=1,
    out_channels=16,
    kernel_size=3
)

print(test_conv)
print("Output Channel = 16")
print("Feature Map 수 = 16")


print("\n문제 4")
print("Input Shape : [64, 1, 28, 28]")
print("Conv2d      : 1 → 8")
print("Output Channel = 8")


# ------------------------------------------------------------
# 10. 마지막 빈칸 문제
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("Step 10. 마지막 빈칸 문제")
print("=" * 60)

print("""
Input
[64, 1, 28, 28]

        ↓

nn.Conv2d(1, 8, 3)

        ↓

Output
[64, ___, ___, ___]
""")

print("Part 3에서 반드시 맞혀야 하는 값")
print("→ [64, 8, ?, ?]")

print("\n핵심 관계")
print("""
하나의 Kernel
        ↓
하나의 Feature Map

여러 Kernel
        ↓
여러 Feature Map
        ↓
Output Channel
""")


# ------------------------------------------------------------
# 11. 최종 Check
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("교육생용 최종 Check")
print("=" * 60)

print("[N, C, H, W]")
print("N = Batch")
print("C = Channel")
print("H = Height")
print("W = Width")

print("\nMNIST Input Channel = 1")
print("RGB Input Channel   = 3")

print("\nnn.Conv2d(1, 8, 3)")
print("1 = Input Channel")
print("8 = Output Channel")
print("3 = Kernel Size")

print("\nOutput Channel = Feature Map 수")


# ------------------------------------------------------------
# 12. 전체 관계 최종 정리
# ------------------------------------------------------------

print("\n")
print("=" * 60)
print("최종 정리")
print("=" * 60)

print("""
Input
[64, 1, 28, 28]
        │
        ▼
nn.Conv2d(1, 8, 3)
        │
        ▼
Output
[64, 8, 26, 26]
     ↑
 Output Channel
     =
 Feature Map 수
     =
 Kernel 수
""")

print("마무리:")
print("CNN의 Tensor Shape은 [Batch, Channel, Height, Width] 순서로 읽습니다.")
print("Conv2d의 out_channels는 만들어지는 Feature Map의 수를 결정합니다.")