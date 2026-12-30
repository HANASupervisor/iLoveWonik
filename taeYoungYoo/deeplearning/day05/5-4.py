import torch
import torch.nn as nn


# ============================================================
# Mini 실습 ④ — PyTorch로 Shape 확인하기
# ============================================================

print("=" * 70)
print("Mini 실습 ④ — PyTorch로 Shape 확인하기")
print("=" * 70)


# ------------------------------------------------------------
# Step 1. PyTorch 준비
# ------------------------------------------------------------

print("\n[Step 1] PyTorch 준비")

print("""
torch
→ Tensor 생성

torch.nn
→ Neural Network Layer 사용
""")


# ------------------------------------------------------------
# Step 2. Input Tensor 생성
# ------------------------------------------------------------

print("=" * 70)
print("[Step 2] Input Tensor 생성")
print("=" * 70)

x = torch.randn(
    64,
    8,
    28,
    28
)

print("\nInput Tensor Shape")
print(x.shape)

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


# ------------------------------------------------------------
# Step 3. Max Pooling Layer 생성
# ------------------------------------------------------------

print("=" * 70)
print("[Step 3] MaxPool2d 생성")
print("=" * 70)

pool = nn.MaxPool2d(
    kernel_size=2,
    stride=2
)

print(pool)

print("""
kernel_size = 2
→ 2 × 2 영역을 본다.

stride = 2
→ 두 칸씩 이동한다.
""")


# ------------------------------------------------------------
# Step 4. 실행 전에 Shape 예측
# ------------------------------------------------------------

print("=" * 70)
print("[Step 4] Output Shape 예측")
print("=" * 70)

print("""
Input

[64, 8, 28, 28]

        ↓
    MaxPool2d(2)

Output

[ ?, ?, ?, ? ]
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
""")

expected_shape = torch.Size([
    64,
    8,
    14,
    14
])

print("예상 Output Shape:")
print(expected_shape)


# ------------------------------------------------------------
# Step 5. Max Pooling 적용
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 5] Max Pooling 적용")
print("=" * 70)

output = pool(x)

print("""
실행 코드

output = pool(x)
""")


# ------------------------------------------------------------
# Step 6. Input / Output Shape 확인
# ------------------------------------------------------------

print("=" * 70)
print("[Step 6] Input / Output Shape 확인")
print("=" * 70)

print(
    "Input :",
    x.shape
)

print(
    "Output:",
    output.shape
)


# ------------------------------------------------------------
# Step 7. 예상 결과와 실제 결과 비교
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 7] 예상 vs 실제")
print("=" * 70)

print(
    "예상:",
    expected_shape
)

print(
    "실제:",
    output.shape
)

is_same = (
    output.shape
    == expected_shape
)

print(
    "일치:",
    is_same
)

if is_same:
    print(
        "예측한 Shape과 실제 결과가 같습니다."
    )
else:
    print(
        "Shape을 다시 확인해 주세요."
    )


# ------------------------------------------------------------
# Step 8. 각 Dimension 변화 확인
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 8] N, C, H, W 변화 확인")
print("=" * 70)

print(
    "Batch   :",
    x.shape[0],
    "→",
    output.shape[0]
)

print(
    "Channel :",
    x.shape[1],
    "→",
    output.shape[1]
)

print(
    "Height  :",
    x.shape[2],
    "→",
    output.shape[2]
)

print(
    "Width   :",
    x.shape[3],
    "→",
    output.shape[3]
)

print("""
정리

Batch
64 → 64
유지

Channel
8 → 8
유지

Height
28 → 14
감소

Width
28 → 14
감소
""")


# ------------------------------------------------------------
# Step 9. 다른 Shape으로 변경
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 9] 다른 Input Shape")
print("=" * 70)

x2 = torch.randn(
    32,
    16,
    14,
    14
)

print(
    "\nInput:",
    x2.shape
)

print("""
실행 전에 먼저 예측

[32, 16, 14, 14]

        ↓
    MaxPool2d(2)

[32, 16, 7, 7]
""")

output2 = pool(x2)

print(
    "Output:",
    output2.shape
)


expected_shape2 = torch.Size([
    32,
    16,
    7,
    7
])

print(
    "예상:",
    expected_shape2
)

print(
    "일치:",
    output2.shape
    == expected_shape2
)


# ------------------------------------------------------------
# Step 10. Pooling을 두 번 적용
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 10] Pooling 두 번 적용")
print("=" * 70)

x3 = torch.randn(
    64,
    8,
    28,
    28
)

output3_1 = pool(x3)
output3_2 = pool(output3_1)

print(
    "Input :",
    x3.shape
)

print(
    "Pool 1:",
    output3_1.shape
)

print(
    "Pool 2:",
    output3_2.shape
)

print("""
Shape 변화

[64, 8, 28, 28]

        ↓ Pool 1

[64, 8, 14, 14]

        ↓ Pool 2

[64, 8, 7, 7]
""")

print("""
Channel

8 → 8 → 8

Height / Width

28 → 14 → 7
""")


# ------------------------------------------------------------
# Step 11. 여러 Shape 한번에 테스트
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 11] 여러 Tensor Shape 확인")
print("=" * 70)

test_shapes = [
    (64, 8, 28, 28),
    (32, 16, 14, 14),
    (128, 32, 8, 8),
    (16, 64, 32, 32)
]

for shape in test_shapes:

    test_x = torch.randn(
        *shape
    )

    test_output = pool(
        test_x
    )

    print(
        "\nInput :",
        test_x.shape
    )

    print(
        "Output:",
        test_output.shape
    )


# ------------------------------------------------------------
# Step 12. Conv → ReLU → Pool 준비
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 12] Conv → ReLU → Pool")
print("=" * 70)

conv = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=3,
    stride=1,
    padding=1
)

relu = nn.ReLU()

pool2 = nn.MaxPool2d(
    kernel_size=2,
    stride=2
)


# ------------------------------------------------------------
# Step 13. CNN Input 생성
# ------------------------------------------------------------

cnn_x = torch.randn(
    64,
    1,
    28,
    28
)

print(
    "\nInput:",
    cnn_x.shape
)


# ------------------------------------------------------------
# Step 14. Convolution 적용
# ------------------------------------------------------------

cnn_x = conv(
    cnn_x
)

print(
    "Conv :",
    cnn_x.shape
)

print("""
Conv2d 결과

[64, 1, 28, 28]

        ↓
       Conv

[64, 8, 28, 28]

Channel
1 → 8
""")


# ------------------------------------------------------------
# Step 15. ReLU 적용
# ------------------------------------------------------------

cnn_x = relu(
    cnn_x
)

print(
    "ReLU :",
    cnn_x.shape
)

print("""
ReLU

Shape 변화 없음

[64, 8, 28, 28]
        ↓
      ReLU
        ↓
[64, 8, 28, 28]
""")


# ------------------------------------------------------------
# Step 16. Pooling 적용
# ------------------------------------------------------------

cnn_x = pool2(
    cnn_x
)

print(
    "Pool :",
    cnn_x.shape
)

print("""
Pooling 결과

[64, 8, 28, 28]

        ↓
    MaxPool2d(2)

[64, 8, 14, 14]
""")


# ------------------------------------------------------------
# Step 17. CNN 전체 Shape 흐름
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 17] CNN 전체 Shape 흐름")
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


# ------------------------------------------------------------
# Step 18. Conv / ReLU / Pool 역할 비교
# ------------------------------------------------------------

print("=" * 70)
print("[Step 18] Layer 역할 비교")
print("=" * 70)

print("""
Conv2d
→ Feature 추출
→ Channel 변경 가능

ReLU
→ 비선형성 추가
→ Shape은 일반적으로 유지

MaxPool2d
→ Feature Map 축소
→ Channel 유지
→ Height / Width 감소
""")


# ------------------------------------------------------------
# Step 19. 최종 Check
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 19] 최종 Check")
print("=" * 70)

print("""
Q1.

nn.MaxPool2d(2)는
몇 × 몇 영역을 보는가?

정답
→ 2 × 2


Q2.

[64, 8, 28, 28]

        ↓
    MaxPool2d(2)

결과 Shape은?

정답
→ [64, 8, 14, 14]


Q3.

Pooling 후 Channel은?

정답
→ 8로 유지


Q4.

Pooling에서 주로 감소하는 Dimension은?

정답
→ Height, Width
""")


# ------------------------------------------------------------
# Step 20. 최종 정리
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[Step 20] 최종 정리")
print("=" * 70)

print("""
PyTorch Max Pooling

pool = nn.MaxPool2d(
    kernel_size=2,
    stride=2
)

output = pool(x)


반드시 기억할 Shape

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

nn.MaxPool2d()는
Feature Map의 작은 영역에서 최대값을 선택하여
일반적으로 Channel은 유지하면서
Height와 Width를 줄인다.
""")