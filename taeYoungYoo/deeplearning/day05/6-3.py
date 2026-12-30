import torch
import torch.nn as nn
import math


# ============================================================
# Mini 실습 ③ — Stride 바꾸기
#
# 실습 목표
# Conv2d의 stride 값을 변경하면
# Output Tensor의 Height와 Width가 어떻게 변하는지 확인한다.
#
# 고정 조건
# in_channels  = 1
# out_channels = 8
# kernel_size  = 3
# padding      = 1
#
# 변경 조건
# stride = 1 → 2 → 3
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

현재 Input

[1, 1, 28, 28]
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 2. stride = 1
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 2. stride = 1")
print("=" * 60)

conv_s1 = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=3,
    stride=1,
    padding=1
)

out_s1 = conv_s1(x)

print("Input Shape  :", x.shape)
print("Output Shape :", out_s1.shape)

print("""
Shape 변화

Input
[1, 1, 28, 28]

        ↓
     Conv2d

out_channels = 8
kernel_size  = 3
stride       = 1
padding      = 1

        ↓

Output
[1, 8, 28, 28]


확인

Channel
1 → 8

Height
28 → 28

Width
28 → 28
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 3. stride = 1 출력 크기 계산
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 3. stride = 1 출력 크기 계산")
print("=" * 60)

input_size = 28
kernel_size = 3
padding = 1
stride = 1

output_size_s1 = math.floor(
    (input_size + 2 * padding - kernel_size) / stride
) + 1

print("Input Size  :", input_size)
print("Kernel Size :", kernel_size)
print("Padding     :", padding)
print("Stride      :", stride)
print("Output Size :", output_size_s1)

print("""
공식

Output =
floor(
    (Input + 2 × Padding - Kernel) / Stride
) + 1

계산

(28 + 2×1 - 3) / 1 + 1

= 28
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 4. stride = 2
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 4. stride = 2")
print("=" * 60)

conv_s2 = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=3,
    stride=2,
    padding=1
)

out_s2 = conv_s2(x)

print("Input Shape  :", x.shape)
print("Output Shape :", out_s2.shape)

print("""
Shape 변화

Input
[1, 1, 28, 28]

        ↓
     Conv2d

out_channels = 8
kernel_size  = 3
stride       = 2
padding      = 1

        ↓

Output
[1, 8, 14, 14]


확인

Channel
1 → 8

Height
28 → 14

Width
28 → 14
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 5. stride = 2 출력 크기 계산
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 5. stride = 2 출력 크기 계산")
print("=" * 60)

stride = 2

output_size_s2 = math.floor(
    (input_size + 2 * padding - kernel_size) / stride
) + 1

print("Input Size  :", input_size)
print("Kernel Size :", kernel_size)
print("Padding     :", padding)
print("Stride      :", stride)
print("Output Size :", output_size_s2)

print("""
계산

floor(
    (28 + 2×1 - 3) / 2
) + 1

= floor(27 / 2) + 1
= floor(13.5) + 1
= 13 + 1
= 14


따라서

28 × 28
   ↓
14 × 14
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 6. stride=1과 stride=2 비교
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 6. stride 결과 비교")
print("=" * 60)

print(
    f"stride=1 -> {out_s1.shape}"
)

print(
    f"stride=2 -> {out_s2.shape}"
)

print("""
결과 정리

stride = 1
→ [1, 8, 28, 28]

stride = 2
→ [1, 8, 14, 14]


핵심

Channel
8 → 8

Height
28 → 14

Width
28 → 14
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 7. 반복문으로 한 번에 비교
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 7. 반복문으로 stride 비교")
print("=" * 60)

stride_list = [
    1,
    2,
    3,
    4,
    5
]

for stride in stride_list:

    conv = nn.Conv2d(
        in_channels=1,
        out_channels=8,
        kernel_size=3,
        stride=stride,
        padding=1
    )

    out = conv(x)

    print(
        f"stride={stride} "
        f"-> {out.shape}"
    )

print("-" * 60)


# ------------------------------------------------------------
# Step 8. Shape 각 차원 비교
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 8. Shape 각 차원 비교")
print("=" * 60)

results = [
    ("stride=1", out_s1),
    ("stride=2", out_s2)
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
확인할 점

out_channels = 8

을 고정했기 때문에
Output Channel은 계속 8입니다.

stride를 변경하면서
달라지는 부분은

Height와 Width입니다.
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 9. Padding 실습과 연결
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 9. Padding과 Stride 비교")
print("=" * 60)

print("""
Input Size = 28 × 28
Kernel Size = 3 × 3


Case 1

padding = 0
stride  = 1

28 × 28
   ↓
26 × 26


Case 2

padding = 1
stride  = 1

28 × 28
   ↓
28 × 28


Case 3

padding = 1
stride  = 2

28 × 28
   ↓
14 × 14


정리

padding
→ 입력 가장자리를 어떻게 처리할 것인가?

stride
→ Kernel을 몇 칸씩 이동할 것인가?
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 10. 추가 실습 — stride = 3
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 10. 추가 실습 — stride = 3")
print("=" * 60)

conv_s3 = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=3,
    stride=3,
    padding=1
)

out_s3 = conv_s3(x)

print("Input Shape  :", x.shape)
print("Output Shape :", out_s3.shape)

print("-" * 60)


# ------------------------------------------------------------
# Step 11. stride = 3 출력 크기 공식 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 11. stride = 3 출력 크기 계산")
print("=" * 60)

stride = 3

output_size_s3 = math.floor(
    (input_size + 2 * padding - kernel_size) / stride
) + 1

print("Input Size  :", input_size)
print("Kernel Size :", kernel_size)
print("Padding     :", padding)
print("Stride      :", stride)
print("Output Size :", output_size_s3)

print("""
계산

floor(
    (28 + 2×1 - 3) / 3
) + 1

= floor(27 / 3) + 1
= 9 + 1
= 10
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 12. stride=1,2,3 전체 비교
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 12. stride 전체 비교")
print("=" * 60)

print(
    f"stride=1 -> {out_s1.shape}"
)

print(
    f"stride=2 -> {out_s2.shape}"
)

print(
    f"stride=3 -> {out_s3.shape}"
)

print("""
공간 크기 변화

stride = 1
28 × 28

stride = 2
14 × 14

stride = 3
10 × 10
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 13. 전체 결과를 반복문으로 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 13. stride=1,2,3 반복 실행")
print("=" * 60)

for stride in [1, 2, 3]:

    conv = nn.Conv2d(
        in_channels=1,
        out_channels=8,
        kernel_size=3,
        stride=stride,
        padding=1
    )

    out = conv(x)

    print(
        f"stride={stride} "
        f"-> {out.shape}"
    )

print("-" * 60)


# ------------------------------------------------------------
# Step 14. 교육생 예측 실습
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 14. 교육생 예측 실습")
print("=" * 60)

print("""
다음 코드를 실행하기 전에
Output Shape을 예상해 보세요.

Conv2d 조건

in_channels  = 1
out_channels = 16
kernel_size  = 3
stride       = 2
padding      = 1

Input Shape

[1, 1, 28, 28]

Output Shape은?
""")

conv_predict = nn.Conv2d(
    in_channels=1,
    out_channels=16,
    kernel_size=3,
    stride=2,
    padding=1
)

out_predict = conv_predict(x)

print(
    "실제 Output Shape :",
    out_predict.shape
)

print("""
정답

[1, 16, 14, 14]


이유

out_channels = 16
→ Channel = 16

stride = 2
→ 공간 크기 감소

28 × 28
→
14 × 14
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 15. Conv → ReLU → Pool 연결 준비
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 15. 다음 실습 연결")
print("Conv → ReLU → Pool")
print("=" * 60)

model = nn.Sequential(

    nn.Conv2d(
        in_channels=1,
        out_channels=8,
        kernel_size=3,
        stride=1,
        padding=1
    ),

    nn.ReLU(),

    nn.MaxPool2d(
        kernel_size=2,
        stride=2
    )
)

print(model)

print("""
예상 Shape

Input
[1, 1, 28, 28]

       ↓ Conv2d

[1, 8, 28, 28]

       ↓ ReLU

[1, 8, 28, 28]

       ↓ MaxPool2d

[1, 8, 14, 14]
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 16. CNN Block 실제 실행
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 16. Conv → ReLU → Pool 실행")
print("=" * 60)

out_model = model(x)

print(
    "Input Shape :",
    x.shape
)

print(
    "Final Output Shape :",
    out_model.shape
)

print("-" * 60)


# ------------------------------------------------------------
# Step 17. Layer별 Shape 추적
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 17. Layer별 Shape 추적")
print("=" * 60)

temp = x

print(
    "Input      ->",
    temp.shape
)

for layer in model:

    temp = layer(temp)

    print(
        f"{layer.__class__.__name__:12s}"
        f" -> {temp.shape}"
    )

print("-" * 60)


# ------------------------------------------------------------
# Step 18. 최종 정리
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 18. 최종 정리")
print("=" * 60)

print("""
Input
[1, 1, 28, 28]

                 │
       ┌─────────┴─────────┐
       │                   │
       ▼                   ▼

   stride = 1          stride = 2

       │                   │
       ▼                   ▼

[1, 8, 28, 28]      [1, 8, 14, 14]

       │                   │
       ▼                   ▼

  한 칸씩 이동          두 칸씩 이동

       │                   │
       ▼                   ▼

 공간 크기 유지        공간 크기 감소


핵심

1. stride는 Kernel이 이동하는 간격이다.

2. stride=1이면
   Kernel이 한 칸씩 이동한다.

3. stride=2이면
   Kernel이 두 칸씩 이동한다.

4. stride가 커질수록
   계산 위치가 줄어든다.

5. 그 결과
   Feature Map의 Height와 Width도
   작아질 수 있다.

6. Channel 수는 stride가 아니라
   out_channels가 결정한다.

7. Output Size는
   Input, Kernel Size,
   Padding, Stride를
   함께 고려해서 결정해야 한다.
""")

print("=" * 60)
print("Mini 실습 ③ 완료")
print("=" * 60)