import torch
import torch.nn as nn
import math


# ============================================================
# Mini 실습 ② — Padding 바꾸기
#
# 실습 목표
# Conv2d의 padding 값을 변경하면
# Output Tensor의 Height와 Width가 어떻게 변하는지 확인한다.
#
# 고정 조건
# in_channels  = 1
# out_channels = 8
# kernel_size  = 3
# stride       = 1
#
# 변경 조건
# padding = 0 → 1 → 2
# ============================================================


# ------------------------------------------------------------
# Step 1. Input Tensor 생성
# ------------------------------------------------------------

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
# Step 2. padding = 0
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 2. padding = 0")
print("=" * 60)

conv_p0 = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=3,
    stride=1,
    padding=0
)

out_p0 = conv_p0(x)

print("Input Shape  :", x.shape)
print("Output Shape :", out_p0.shape)

print("""
Shape 변화

Input
[1, 1, 28, 28]

        ↓
     Conv2d
 kernel_size = 3
 stride      = 1
 padding     = 0

        ↓

Output
[1, 8, 26, 26]
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 3. padding = 0 출력 크기 공식 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 3. padding = 0 출력 크기 계산")
print("=" * 60)

input_size = 28
kernel_size = 3
stride = 1
padding = 0

output_size = math.floor(
    (input_size + 2 * padding - kernel_size) / stride
) + 1

print("Input Size  :", input_size)
print("Kernel Size :", kernel_size)
print("Stride      :", stride)
print("Padding     :", padding)
print("Output Size :", output_size)

print("""
공식

Output =
floor(
    (Input + 2 * Padding - Kernel) / Stride
) + 1
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 4. padding = 1
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 4. padding = 1")
print("=" * 60)

conv_p1 = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=3,
    stride=1,
    padding=1
)

out_p1 = conv_p1(x)

print("Input Shape  :", x.shape)
print("Output Shape :", out_p1.shape)

print("""
Shape 변화

Input
[1, 1, 28, 28]

        ↓
     Conv2d
 kernel_size = 3
 stride      = 1
 padding     = 1

        ↓

Output
[1, 8, 28, 28]
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 5. padding = 1 출력 크기 공식 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 5. padding = 1 출력 크기 계산")
print("=" * 60)

padding = 1

output_size = math.floor(
    (input_size + 2 * padding - kernel_size) / stride
) + 1

print("Input Size  :", input_size)
print("Kernel Size :", kernel_size)
print("Stride      :", stride)
print("Padding     :", padding)
print("Output Size :", output_size)

print("""
kernel_size = 3
stride      = 1
padding     = 1

이면

28 × 28
   ↓
28 × 28

공간 크기가 유지됩니다.
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 6. padding = 2
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 6. padding = 2")
print("=" * 60)

conv_p2 = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=3,
    stride=1,
    padding=2
)

out_p2 = conv_p2(x)

print("Input Shape  :", x.shape)
print("Output Shape :", out_p2.shape)

print("""
Shape 변화

Input
[1, 1, 28, 28]

        ↓
     Conv2d
 kernel_size = 3
 stride      = 1
 padding     = 2

        ↓

Output
[1, 8, 30, 30]
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 7. padding = 2 출력 크기 공식 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 7. padding = 2 출력 크기 계산")
print("=" * 60)

padding = 2

output_size = math.floor(
    (input_size + 2 * padding - kernel_size) / stride
) + 1

print("Input Size  :", input_size)
print("Kernel Size :", kernel_size)
print("Stride      :", stride)
print("Padding     :", padding)
print("Output Size :", output_size)

print("""
28 × 28
   ↓
padding = 2
   ↓
30 × 30
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 8. 세 가지 결과 비교
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 8. padding 결과 비교")
print("=" * 60)

print(
    f"padding=0 -> {out_p0.shape}"
)

print(
    f"padding=1 -> {out_p1.shape}"
)

print(
    f"padding=2 -> {out_p2.shape}"
)

print("""
결과 정리

padding = 0
→ [1, 8, 26, 26]

padding = 1
→ [1, 8, 28, 28]

padding = 2
→ [1, 8, 30, 30]
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 9. 반복문으로 한 번에 비교
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 9. 반복문으로 padding 비교")
print("=" * 60)

padding_list = [
    0,
    1,
    2
]

for padding in padding_list:

    conv = nn.Conv2d(
        in_channels=1,
        out_channels=8,
        kernel_size=3,
        stride=1,
        padding=padding
    )

    out = conv(x)

    print(
        f"padding={padding} "
        f"-> {out.shape}"
    )

print("-" * 60)


# ------------------------------------------------------------
# Step 10. Channel / Height / Width 비교
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 10. Shape 각 차원 비교")
print("=" * 60)

results = [
    ("padding=0", out_p0),
    ("padding=1", out_p1),
    ("padding=2", out_p2)
]

for name, output in results:

    batch = output.shape[0]
    channel = output.shape[1]
    height = output.shape[2]
    width = output.shape[3]

    print(
        f"{name:10s} "
        f"| Batch={batch} "
        f"| Channel={channel} "
        f"| Height={height} "
        f"| Width={width}"
    )

print("""
핵심 확인

Channel은 모두 8입니다.

왜냐하면

out_channels = 8

을 모든 실험에서
동일하게 사용했기 때문입니다.

변화하는 것은

Height와 Width입니다.
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 11. 교육생 예측 실습
# out_channels = 16
# padding = 1
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 11. 예측 실습")
print("=" * 60)

print("""
실행하기 전에 예상해 보세요.

Input Shape
[1, 1, 28, 28]

조건

out_channels = 16
kernel_size  = 3
stride       = 1
padding      = 1

Output Shape은?
""")

conv_predict = nn.Conv2d(
    in_channels=1,
    out_channels=16,
    kernel_size=3,
    stride=1,
    padding=1
)

out_predict = conv_predict(x)

print(
    "실제 Output Shape :",
    out_predict.shape
)

print("""
정답

[1, 16, 28, 28]

out_channels = 16
→ Channel = 16

padding = 1
→ 28 × 28 유지
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 12. 추가 실습
# kernel_size = 5
# padding = 0
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 12. 추가 실습 ①")
print("kernel_size = 5, padding = 0")
print("=" * 60)

conv_k5_p0 = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=5,
    stride=1,
    padding=0
)

out_k5_p0 = conv_k5_p0(x)

print(
    "Output Shape :",
    out_k5_p0.shape
)

print("""
예상 결과

[1, 8, 24, 24]

계산

(28 + 2×0 - 5) / 1 + 1
= 24
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 13. 추가 실습
# kernel_size = 5
# padding = 2
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 13. 추가 실습 ②")
print("kernel_size = 5, padding = 2")
print("=" * 60)

conv_k5_p2 = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=5,
    stride=1,
    padding=2
)

out_k5_p2 = conv_k5_p2(x)

print(
    "Output Shape :",
    out_k5_p2.shape
)

print("""
예상 결과

[1, 8, 28, 28]

계산

(28 + 2×2 - 5) / 1 + 1
= 28

kernel_size = 5에서
padding = 2를 사용하면
공간 크기를 유지할 수 있습니다.
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 14. 최종 정리
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 14. 최종 정리")
print("=" * 60)

print("""
Input
[1, 1, 28, 28]

                 │
       ┌─────────┼─────────┐
       │         │         │
       ▼         ▼         ▼

 padding=0   padding=1   padding=2

       │         │         │
       ▼         ▼         ▼

[1,8,26,26] [1,8,28,28] [1,8,30,30]

     감소        유지        증가


핵심

1. padding은 입력 가장자리에
   값을 추가하는 설정입니다.

2. padding은 주로
   Feature Map의 Height와 Width에
   영향을 줍니다.

3. out_channels=8을 고정했기 때문에
   Output Channel은 계속 8입니다.

4. kernel_size=3
   stride=1
   padding=1

   조건에서는

   28 × 28 → 28 × 28

   로 공간 크기를 유지할 수 있습니다.

5. Padding은 Kernel Size와 함께
   생각하는 것이 중요합니다.
""")

print("=" * 60)
print("Mini 실습 ② 완료")
print("=" * 60)