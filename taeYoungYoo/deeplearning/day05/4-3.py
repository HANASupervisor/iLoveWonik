# Mini 실습 ③ — Shape 읽기

import torch
import torch.nn as nn


# =========================================================
# 1. Input Tensor 만들기
# =========================================================

x = torch.randn(32, 1, 28, 28)

print("=" * 70)
print("1. Input Shape 확인")
print("=" * 70)

print("Input Shape:", x.shape)

print()
print("[N, C, H, W]")
print("N =", x.shape[0], "-> Batch Size")
print("C =", x.shape[1], "-> Input Channel")
print("H =", x.shape[2], "-> Height")
print("W =", x.shape[3], "-> Width")

print()
print("해석:")
print("32개의")
print("1 Channel")
print("28 x 28 이미지")


# =========================================================
# 2. 기본 Conv2d 설정 만들기
# =========================================================

print()
print("=" * 70)
print("2. 기본 Conv2d 설정")
print("=" * 70)

conv1 = nn.Conv2d(
    in_channels=1,
    out_channels=16,
    kernel_size=3,
    stride=1,
    padding=1
)

print(conv1)

print()
print("Conv2d 설정 해석")
print("in_channels  = 1  -> 입력 Channel")
print("out_channels = 16 -> 출력 Channel")
print("kernel_size  = 3  -> 3 x 3 Kernel")
print("stride       = 1  -> 한 칸씩 이동")
print("padding      = 1  -> 가장자리에 1칸 추가")


# =========================================================
# 3. 실행 전에 Output Shape 예측
# =========================================================

print()
print("=" * 70)
print("3. Output Shape 예측")
print("=" * 70)

print("""
Input
[32, 1, 28, 28]

        ↓

Conv2d
in_channels  = 1
out_channels = 16
kernel_size  = 3
stride       = 1
padding      = 1

        ↓

Output
[?, ?, ?, ?]
""")

print("Step 1. Batch Size")
print("Input Batch Size = 32")
print("-> Output Batch Size = 32")

print()

print("Step 2. Output Channel")
print("out_channels = 16")
print("-> Output Channel = 16")

print()

print("Step 3. Height / Width")
print("Input = 28 x 28")
print("kernel_size = 3")
print("stride = 1")
print("padding = 1")
print("-> Output = 28 x 28")

print()
print("예상 Output Shape:")
print("[32, 16, 28, 28]")


# =========================================================
# 4. 실제 Forward 실행
# =========================================================

print()
print("=" * 70)
print("4. 실제 Forward 실행")
print("=" * 70)

y1 = conv1(x)

print("Input Shape :", x.shape)
print("Output Shape:", y1.shape)


# =========================================================
# 5. 예상값과 실제값 비교
# =========================================================

print()
print("=" * 70)
print("5. 예상값과 실제값 비교")
print("=" * 70)

expected_shape1 = (32, 16, 28, 28)

print("예상 Shape:", expected_shape1)
print("실제 Shape:", tuple(y1.shape))

if tuple(y1.shape) == expected_shape1:
    print("결과: 예측과 실제 Shape이 일치합니다.")
else:
    print("결과: Shape을 다시 확인해 주세요.")


# =========================================================
# 6. 각 숫자의 출처 확인
# =========================================================

print()
print("=" * 70)
print("6. Output Shape 각 숫자의 의미")
print("=" * 70)

print("""
Output Shape

[32, 16, 28, 28]
 │    │   │   │
 │    │   │   └─ Width
 │    │   └───── Height
 │    └───────── Output Channel
 └────────────── Batch Size
""")

print("32")
print("-> Input의 Batch Size")

print()

print("16")
print("-> out_channels = 16")

print()

print("28 x 28")
print("-> Input Size / Kernel Size / Stride / Padding의 영향을 받음")


# =========================================================
# 7. Output Size 공식 확인
# =========================================================

print()
print("=" * 70)
print("7. Height / Width 공식으로 확인")
print("=" * 70)

input_size = 28
kernel_size = 3
stride = 1
padding = 1

output_size = (
    (input_size + 2 * padding - kernel_size)
    // stride
) + 1

print("Input Size :", input_size)
print("Kernel     :", kernel_size)
print("Stride     :", stride)
print("Padding    :", padding)

print()
print(
    "Output = "
    "floor((Input + 2*Padding - Kernel) / Stride) + 1"
)

print()
print("계산 결과:", output_size)

print()
print("따라서")
print(f"[32, 16, {output_size}, {output_size}]")


# =========================================================
# 8. 조건 A - padding = 0으로 변경
# =========================================================

print()
print("=" * 70)
print("8. 조건 A - padding = 0")
print("=" * 70)

conv2 = nn.Conv2d(
    in_channels=1,
    out_channels=16,
    kernel_size=3,
    stride=1,
    padding=0
)

print(conv2)

print()
print("실행 전 예상:")
print("Batch   -> 32")
print("Channel -> 16")
print("Height  -> 26")
print("Width   -> 26")

print()
print("예상 Shape:")
print("[32, 16, 26, 26]")

y2 = conv2(x)

print()
print("실제 Output Shape:", y2.shape)


# =========================================================
# 9. 조건 B - stride = 2, padding = 1
# =========================================================

print()
print("=" * 70)
print("9. 조건 B - stride = 2, padding = 1")
print("=" * 70)

conv3 = nn.Conv2d(
    in_channels=1,
    out_channels=16,
    kernel_size=3,
    stride=2,
    padding=1
)

print(conv3)

print()
print("실행 전 예상:")
print("Batch   -> 32")
print("Channel -> 16")

output_size3 = (
    (28 + 2 * 1 - 3)
    // 2
) + 1

print("Height  ->", output_size3)
print("Width   ->", output_size3)

print()
print(
    f"예상 Shape: [32, 16, "
    f"{output_size3}, {output_size3}]"
)

y3 = conv3(x)

print()
print("실제 Output Shape:", y3.shape)


# =========================================================
# 10. 세 가지 설정 비교
# =========================================================

print()
print("=" * 70)
print("10. 세 가지 설정 비교")
print("=" * 70)

print(
    "stride=1, padding=1 ->",
    y1.shape
)

print(
    "stride=1, padding=0 ->",
    y2.shape
)

print(
    "stride=2, padding=1 ->",
    y3.shape
)

print()
print("정리")

print("""
stride=1, padding=1
[32, 16, 28, 28]

stride=1, padding=0
[32, 16, 26, 26]

stride=2, padding=1
[32, 16, 14, 14]
""")


# =========================================================
# 11. 무엇이 유지되고 무엇이 바뀌는가?
# =========================================================

print()
print("=" * 70)
print("11. Shape 변화 읽기")
print("=" * 70)

print("""
[32, 16, 28, 28]
[32, 16, 26, 26]
[32, 16, 14, 14]
 ↑    ↑    ↑   ↑
 유지 유지  변화 변화
""")

print("Batch Size")
print("-> Input Batch Size가 유지")

print()

print("Channel")
print("-> out_channels = 16이므로 유지")

print()

print("Height / Width")
print("-> stride와 padding에 따라 변화")


# =========================================================
# 12. 교육생 미션 1
# =========================================================

print()
print("=" * 70)
print("12. 교육생 미션 1")
print("=" * 70)

mission1 = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=3,
    stride=1,
    padding=1
)

print(mission1)

print()
print("예상 Output Shape")
print("[32, 8, 28, 28]")

mission1_output = mission1(x)

print("실제 Output Shape:", mission1_output.shape)


# =========================================================
# 13. 교육생 미션 2
# =========================================================

print()
print("=" * 70)
print("13. 교육생 미션 2")
print("=" * 70)

mission2 = nn.Conv2d(
    in_channels=1,
    out_channels=16,
    kernel_size=3,
    stride=1,
    padding=0
)

print(mission2)

print()
print("예상 Output Shape")
print("[32, 16, 26, 26]")

mission2_output = mission2(x)

print("실제 Output Shape:", mission2_output.shape)


# =========================================================
# 14. 교육생 미션 3
# =========================================================

print()
print("=" * 70)
print("14. 교육생 미션 3")
print("=" * 70)

mission3 = nn.Conv2d(
    in_channels=1,
    out_channels=32,
    kernel_size=3,
    stride=2,
    padding=1
)

print(mission3)

print()
print("예상 Output Shape")
print("[32, 32, 14, 14]")

mission3_output = mission3(x)

print("실제 Output Shape:", mission3_output.shape)


# =========================================================
# 15. 여러 Conv2d 설정을 반복문으로 비교
# =========================================================

print()
print("=" * 70)
print("15. 여러 Conv2d 설정 한 번에 비교")
print("=" * 70)

settings = [
    (8,  3, 1, 1),
    (16, 3, 1, 0),
    (32, 3, 2, 1)
]

for out_ch, kernel, stride, padding in settings:

    conv = nn.Conv2d(
        in_channels=1,
        out_channels=out_ch,
        kernel_size=kernel,
        stride=stride,
        padding=padding
    )

    y = conv(x)

    print(
        f"out_channels={out_ch}, "
        f"kernel={kernel}, "
        f"stride={stride}, "
        f"padding={padding}"
    )

    print("Input :", list(x.shape))
    print("Output:", list(y.shape))
    print("-" * 50)


# =========================================================
# 16. 최종 핵심 정리
# =========================================================

print()
print("=" * 70)
print("16. 핵심 정리")
print("=" * 70)

print("""
Conv2d Output Shape

[N, C, H, W]
""")

print("""
N
↓
Input의 Batch Size
""")

print("""
C
↓
out_channels
""")

print("""
H / W
↓
Input Size
Kernel Size
Stride
Padding
""")

print("""
즉,

Input Batch Size
      ↓
      N

out_channels
      ↓
      C

kernel / stride / padding
      ↓
     H / W
""")