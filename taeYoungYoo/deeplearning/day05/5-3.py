import torch
import torch.nn as nn


# ============================================================
# Mini 실습 ③ — Tensor Shape을 예측해 보자
# ============================================================

print("=" * 70)
print("Mini 실습 ③ — Tensor Shape을 예측해 보자")
print("=" * 70)


# ------------------------------------------------------------
# Step 1. MaxPool2d 준비
# ------------------------------------------------------------

pool = nn.MaxPool2d(
    kernel_size=2,
    stride=2
)

print("\n[Step 1] MaxPool2d 설정")

print("""
kernel_size = 2
→ 2 × 2 영역을 본다.

stride = 2
→ 두 칸씩 이동한다.

이번 예제에서는

Batch   → 유지
Channel → 유지
Height  → 절반
Width   → 절반
""")


# ------------------------------------------------------------
# Step 2. 문제 ① Shape 예측
# ------------------------------------------------------------

print("=" * 70)
print("[Step 2] 문제 ①")
print("=" * 70)

x1 = torch.randn(
    64,
    8,
    28,
    28
)

print("\nInput Shape")
print(x1.shape)

print("""
Shape 의미

[64, 8, 28, 28]

  ↓   ↓   ↓   ↓

  N   C   H   W

Batch   = 64
Channel = 8
Height  = 28
Width   = 28
""")

print("""
예측

Batch
64 → 64

Channel
8 → 8

Height
28 → 14

Width
28 → 14

예상 Output Shape

[64, 8, 14, 14]
""")


# ------------------------------------------------------------
# Step 3. 문제 ① 실제 실행
# ------------------------------------------------------------

print("=" * 70)
print("[Step 3] 문제 ① PyTorch 검증")
print("=" * 70)

output1 = pool(x1)

print("\nInput : ", x1.shape)
print("Output: ", output1.shape)

expected1 = torch.Size([
    64,
    8,
    14,
    14
])

print("\n예상 Shape:")
print(expected1)

print("\n실제 Shape:")
print(output1.shape)

print("\n예상과 실제가 같은가?")
print(
    output1.shape
    == expected1
)


# ------------------------------------------------------------
# Step 4. 문제 ② Shape 예측
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 4] 문제 ②")
print("=" * 70)

x2 = torch.randn(
    32,
    16,
    14,
    14
)

print("\nInput Shape")
print(x2.shape)

print("""
예측

Batch
32 → 32

Channel
16 → 16

Height
14 → 7

Width
14 → 7

예상 Output Shape

[32, 16, 7, 7]
""")


# ------------------------------------------------------------
# Step 5. 문제 ② 실제 실행
# ------------------------------------------------------------

print("=" * 70)
print("[Step 5] 문제 ② PyTorch 검증")
print("=" * 70)

output2 = pool(x2)

print("\nInput : ", x2.shape)
print("Output: ", output2.shape)

expected2 = torch.Size([
    32,
    16,
    7,
    7
])

print("\n예상 Shape:")
print(expected2)

print("\n실제 Shape:")
print(output2.shape)

print("\n예상과 실제가 같은가?")
print(
    output2.shape
    == expected2
)


# ------------------------------------------------------------
# Step 6. 문제 ③ Shape 예측
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 6] 문제 ③")
print("=" * 70)

x3 = torch.randn(
    128,
    32,
    8,
    8
)

print("\nInput Shape")
print(x3.shape)

print("""
예상

[128, 32, 8, 8]

        ↓
    MaxPool2d(2)

[128, 32, 4, 4]
""")


# ------------------------------------------------------------
# Step 7. 문제 ③ 실제 실행
# ------------------------------------------------------------

print("=" * 70)
print("[Step 7] 문제 ③ PyTorch 검증")
print("=" * 70)

output3 = pool(x3)

print("\nInput : ", x3.shape)
print("Output: ", output3.shape)

expected3 = torch.Size([
    128,
    32,
    4,
    4
])

print("\n예상과 실제가 같은가?")
print(
    output3.shape
    == expected3
)


# ------------------------------------------------------------
# Step 8. 세 문제 결과 한번에 비교
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 8] Shape 변화 비교")
print("=" * 70)

print(
    x1.shape,
    "→",
    output1.shape
)

print(
    x2.shape,
    "→",
    output2.shape
)

print(
    x3.shape,
    "→",
    output3.shape
)

print("""
정리

[64, 8, 28, 28]
→
[64, 8, 14, 14]


[32, 16, 14, 14]
→
[32, 16, 7, 7]


[128, 32, 8, 8]
→
[128, 32, 4, 4]
""")


# ------------------------------------------------------------
# Step 9. Batch / Channel / Height / Width 비교
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 9] 각 Dimension 변화")
print("=" * 70)

input_shape = x1.shape
output_shape = output1.shape

print(
    "Batch   :",
    input_shape[0],
    "→",
    output_shape[0]
)

print(
    "Channel :",
    input_shape[1],
    "→",
    output_shape[1]
)

print(
    "Height  :",
    input_shape[2],
    "→",
    output_shape[2]
)

print(
    "Width   :",
    input_shape[3],
    "→",
    output_shape[3]
)


# ------------------------------------------------------------
# Step 10. Channel 오개념 확인
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 10] Channel 확인")
print("=" * 70)

print("""
Input

[32, 16, 14, 14]

        ↓
    MaxPool2d(2)

Output

[32, 16, 7, 7]
""")

print(
    "Pooling 전 Channel:",
    x2.shape[1]
)

print(
    "Pooling 후 Channel:",
    output2.shape[1]
)

if x2.shape[1] == output2.shape[1]:

    print(
        "\nChannel은 그대로 유지됩니다."
    )


# ------------------------------------------------------------
# Step 11. 일부러 틀린 Shape 찾아보기
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 11] 틀린 Shape 찾아보기")
print("=" * 70)

print("""
Input

[64, 8, 28, 28]

MaxPool2d(2) 적용 후 올바른 결과는?

A. [64, 8, 28, 28]

B. [64, 8, 14, 14]

C. [64, 4, 14, 14]

D. [32, 8, 14, 14]
""")

correct_answer = [
    64,
    8,
    14,
    14
]

actual_answer = list(
    output1.shape
)

print(
    "실제 결과:",
    actual_answer
)

if actual_answer == correct_answer:

    print(
        "정답: B"
    )

print("""
오답 이유

A
→ Height / Width가 줄지 않음

C
→ Channel까지 줄어듦

D
→ Batch까지 줄어듦
""")


# ------------------------------------------------------------
# Step 12. Shape 계산 함수 만들기
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 12] Shape 예측 함수")
print("=" * 70)


def predict_pool_shape(
        batch,
        channel,
        height,
        width
):

    output_height = height // 2
    output_width = width // 2

    return (
        batch,
        channel,
        output_height,
        output_width
    )


predicted = predict_pool_shape(
    64,
    8,
    28,
    28
)

print(
    "예측 Shape:",
    predicted
)

print(
    "실제 Shape:",
    tuple(output1.shape)
)


# ------------------------------------------------------------
# Step 13. 여러 Shape 자동 테스트
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 13] 여러 Tensor 자동 테스트")
print("=" * 70)

test_shapes = [
    (64, 8, 28, 28),
    (32, 16, 14, 14),
    (128, 32, 8, 8),
    (16, 64, 32, 32)
]

for shape in test_shapes:

    x = torch.randn(
        *shape
    )

    output = pool(x)

    predicted = predict_pool_shape(
        *shape
    )

    print(
        "\nInput :",
        shape
    )

    print(
        "예측  :",
        predicted
    )

    print(
        "실제  :",
        tuple(output.shape)
    )

    print(
        "일치  :",
        predicted
        == tuple(output.shape)
    )


# ------------------------------------------------------------
# Step 14. CNN 흐름으로 확장
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 14] Conv → ReLU → Pool")
print("=" * 70)

conv = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=3,
    stride=1,
    padding=1
)

relu = nn.ReLU()

pool = nn.MaxPool2d(
    kernel_size=2,
    stride=2
)


x = torch.randn(
    64,
    1,
    28,
    28
)

print(
    "\nInput:",
    x.shape
)

x = conv(x)

print(
    "Conv :",
    x.shape
)

x = relu(x)

print(
    "ReLU :",
    x.shape
)

x = pool(x)

print(
    "Pool :",
    x.shape
)


# ------------------------------------------------------------
# Step 15. CNN Shape 변화 설명
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 15] CNN Shape 변화")
print("=" * 70)

print("""
Input

[64, 1, 28, 28]

        ↓
      Conv2d
       1 → 8

[64, 8, 28, 28]

        ↓
       ReLU

[64, 8, 28, 28]

        ↓
    MaxPool2d(2)

[64, 8, 14, 14]
""")

print("""
Conv2d
→ Channel
  1 → 8

ReLU
→ Shape 유지

MaxPool2d
→ Channel 유지
→ Height / Width 감소
""")


# ------------------------------------------------------------
# Step 16. 최종 Check
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 16] 최종 Check")
print("=" * 70)

print("""
Q1.
[N, C, H, W]에서
Pooling이 주로 변경하는 것은?

정답
→ H, W


Q2.
Pooling 후 Batch는?

정답
→ 유지


Q3.
Pooling 후 Channel은?

정답
→ 일반적으로 유지


Q4.

[32, 16, 14, 14]

        ↓
    MaxPool2d(2)

결과는?

정답
→ [32, 16, 7, 7]
""")


# ------------------------------------------------------------
# Step 17. 최종 정리
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 17] 최종 정리")
print("=" * 70)

print("""
반드시 기억해야 할 Shape

[64, 8, 28, 28]

        ↓
    MaxPool2d(2)

[64, 8, 14, 14]


Batch

64 → 64


Channel

8 → 8


Height

28 → 14


Width

28 → 14


핵심 한 문장

MaxPool2d(2)는 일반적인 설정에서
Batch와 Channel은 유지하면서
Feature Map의 Height와 Width를 줄인다.
""")