import torch
import torch.nn as nn


# ============================================================
# Mini 실습 ④ — Conv → ReLU → Pool
#
# 실습 목표
# Conv2d → ReLU → MaxPool2d를 하나의 CNN Block으로 연결하고,
# 각 단계에서 Tensor Shape이 어떻게 변하는지 확인한다.
#
# 핵심 흐름
#
# Input
# [1, 1, 28, 28]
#       ↓
# Conv2d
# [1, 8, 28, 28]
#       ↓
# ReLU
# [1, 8, 28, 28]
#       ↓
# MaxPool2d
# [1, 8, 14, 14]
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
# Step 2. Conv2d Layer 생성
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 2. Conv2d 만들기")
print("=" * 60)

conv = nn.Conv2d(
    in_channels=1,
    out_channels=8,
    kernel_size=3,
    stride=1,
    padding=1
)

print(conv)

print("""
Conv2d 설정

in_channels = 1
→ 입력 Channel

out_channels = 8
→ 8개의 Feature Map 생성

kernel_size = 3
→ 3 × 3 Kernel

stride = 1
→ 한 칸씩 이동

padding = 1
→ 공간 크기 유지
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 3. Conv2d Forward
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 3. Conv2d Forward")
print("=" * 60)

x_conv = conv(x)

print("Input Shape :", x.shape)
print("Conv Shape  :", x_conv.shape)

print("""
Shape 변화

Input
[1, 1, 28, 28]

       ↓ Conv2d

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
# Step 4. ReLU Layer 생성 및 실행
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 4. ReLU 실행")
print("=" * 60)

relu = nn.ReLU()

x_relu = relu(x_conv)

print("Conv Shape :", x_conv.shape)
print("ReLU Shape :", x_relu.shape)

print("""
Shape 변화

Conv2d
[1, 8, 28, 28]

       ↓ ReLU

[1, 8, 28, 28]


ReLU는 Shape을 바꾸지 않습니다.

대신 Tensor 값에 대해

음수 → 0
양수 → 그대로

변환합니다.
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 5. ReLU 전후 값 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 5. ReLU 전후 값 확인")
print("=" * 60)

print(
    "Conv Min Value :",
    x_conv.min().item()
)

print(
    "ReLU Min Value :",
    x_relu.min().item()
)

print(
    "Conv Max Value :",
    x_conv.max().item()
)

print(
    "ReLU Max Value :",
    x_relu.max().item()
)

print("""
확인

Conv2d Output에는
양수와 음수가 존재할 수 있습니다.

ReLU 이후에는
음수 값이 0으로 변환됩니다.

따라서 일반적으로

ReLU Min Value = 0.0

을 확인할 수 있습니다.
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 6. ReLU가 0으로 바꾼 값의 개수 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 6. ReLU가 변경한 값 확인")
print("=" * 60)

negative_count = (x_conv < 0).sum().item()
zero_count_after_relu = (x_relu == 0).sum().item()

print(
    "Conv2d Output의 음수 개수 :",
    negative_count
)

print(
    "ReLU 이후 0의 개수        :",
    zero_count_after_relu
)

print("""
Conv2d Output에서 음수였던 값은
ReLU를 통과하면서 0으로 변경됩니다.
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 7. MaxPool2d Layer 생성
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 7. MaxPool2d 만들기")
print("=" * 60)

pool = nn.MaxPool2d(
    kernel_size=2,
    stride=2
)

print(pool)

print("""
MaxPool2d 설정

kernel_size = 2
→ 2 × 2 영역 확인

stride = 2
→ 두 칸씩 이동

결과

28 × 28
   ↓
14 × 14
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 8. MaxPool2d 실행
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 8. MaxPool2d 실행")
print("=" * 60)

x_pool = pool(x_relu)

print("ReLU Shape :", x_relu.shape)
print("Pool Shape :", x_pool.shape)

print("""
Shape 변화

ReLU
[1, 8, 28, 28]

       ↓ MaxPool2d

[1, 8, 14, 14]


확인

Channel
8 → 8

Height
28 → 14

Width
28 → 14
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 9. 전체 Shape 한 번에 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 9. 전체 Shape 확인")
print("=" * 60)

print(
    "Input       :",
    x.shape
)

print(
    "After Conv  :",
    x_conv.shape
)

print(
    "After ReLU  :",
    x_relu.shape
)

print(
    "After Pool  :",
    x_pool.shape
)

print("""
전체 흐름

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
# Step 10. 각 Layer의 역할 정리
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 10. Layer 역할 정리")
print("=" * 60)

print("""
Conv2d
↓
Feature 추출

Channel
1 → 8


ReLU
↓
비선형성 추가

Shape
변화 없음


MaxPool2d
↓
공간 크기 축소

28 × 28
→
14 × 14
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 11. nn.Sequential로 CNN Block 만들기
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 11. nn.Sequential로 CNN Block 만들기")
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
model 내부 실행 순서

Input
  ↓
Conv2d
  ↓
ReLU
  ↓
MaxPool2d
  ↓
Output
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 12. Sequential 전체 Forward
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 12. CNN Block Forward")
print("=" * 60)

out = model(x)

print(
    "Input Shape :",
    x.shape
)

print(
    "Output Shape:",
    out.shape
)

print("""
예상 결과

Input
[1, 1, 28, 28]

       ↓

CNN Block

       ↓

Output
[1, 8, 14, 14]
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 13. Sequential 내부 Shape 추적
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 13. Layer별 Shape 추적")
print("=" * 60)

temp = x

print(
    f"{'Input':12s}"
    f" -> {temp.shape}"
)

for layer in model:

    temp = layer(temp)

    print(
        f"{layer.__class__.__name__:12s}"
        f" -> {temp.shape}"
    )

print("""
핵심 습관

CNN Layer를 추가할 때마다

현재 Shape은?
        ↓
다음 Layer는?
        ↓
Output Shape은?

을 확인합니다.
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 14. 수동 실행 결과와 Sequential 결과 비교
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 14. 수동 실행 vs Sequential 비교")
print("=" * 60)

print(
    "수동 실행 Output Shape :",
    x_pool.shape
)

print(
    "Sequential Output Shape:",
    out.shape
)

print(
    "Shape 동일 여부 :",
    x_pool.shape == out.shape
)

print("""
두 방식 모두

Conv2d
→ ReLU
→ MaxPool2d

순서로 실행되므로
Output Shape은 동일합니다.
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 15. out_channels = 16으로 변경
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 15. 파라미터 변경 실험")
print("out_channels = 8 → 16")
print("=" * 60)

model_16 = nn.Sequential(

    nn.Conv2d(
        in_channels=1,
        out_channels=16,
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

out_16 = model_16(x)

print(
    "Input Shape :",
    x.shape
)

print(
    "Output Shape:",
    out_16.shape
)

print("""
예상 Shape

Input
[1, 1, 28, 28]

       ↓ Conv2d

[1, 16, 28, 28]

       ↓ ReLU

[1, 16, 28, 28]

       ↓ MaxPool2d

[1, 16, 14, 14]
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 16. out_channels=16 모델 Layer별 Shape 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 16. out_channels=16 Shape 추적")
print("=" * 60)

temp = x

print(
    f"{'Input':12s}"
    f" -> {temp.shape}"
)

for layer in model_16:

    temp = layer(temp)

    print(
        f"{layer.__class__.__name__:12s}"
        f" -> {temp.shape}"
    )

print("-" * 60)


# ------------------------------------------------------------
# Step 17. Pooling 제거 실험
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 17. Pooling 제거")
print("=" * 60)

model_without_pool = nn.Sequential(

    nn.Conv2d(
        in_channels=1,
        out_channels=8,
        kernel_size=3,
        stride=1,
        padding=1
    ),

    nn.ReLU()
)

out_without_pool = model_without_pool(x)

print(
    "Input Shape :",
    x.shape
)

print(
    "Output Shape:",
    out_without_pool.shape
)

print("""
Pooling이 없는 경우

Input
[1, 1, 28, 28]

       ↓ Conv2d

[1, 8, 28, 28]

       ↓ ReLU

[1, 8, 28, 28]


최종 Output

[1, 8, 28, 28]
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 18. Pooling 있음 vs 없음 비교
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 18. Pooling 비교")
print("=" * 60)

print(
    "Pooling 있음 :",
    out.shape
)

print(
    "Pooling 없음 :",
    out_without_pool.shape
)

print("""
Pooling 있음

[1, 8, 28, 28]
        ↓
MaxPool2d
        ↓
[1, 8, 14, 14]


Pooling 없음

[1, 8, 28, 28]
        ↓
최종
        ↓
[1, 8, 28, 28]


따라서

28 × 28
→
14 × 14

로 공간 크기를 줄인 Layer는

MaxPool2d입니다.
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 19. Batch Size 변경 실험
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 19. Batch Size 변경 실험")
print("=" * 60)

x_batch = torch.randn(
    4,
    1,
    28,
    28
)

out_batch = model(x_batch)

print(
    "Input Shape :",
    x_batch.shape
)

print(
    "Output Shape:",
    out_batch.shape
)

print("""
Batch Size를

1 → 4

로 변경하면

Input

[4, 1, 28, 28]

       ↓

Conv → ReLU → Pool

       ↓

Output

[4, 8, 14, 14]


Batch Size는 유지됩니다.
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 20. 여러 Batch에서 Layer별 Shape 추적
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 20. Batch Size=4 Shape 추적")
print("=" * 60)

temp = x_batch

print(
    f"{'Input':12s}"
    f" -> {temp.shape}"
)

for layer in model:

    temp = layer(temp)

    print(
        f"{layer.__class__.__name__:12s}"
        f" -> {temp.shape}"
    )

print("-" * 60)


# ------------------------------------------------------------
# Step 21. 교육생 예측 실습
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 21. 교육생 예측 실습")
print("=" * 60)

print("""
실행하기 전에 예상해 보세요.

Input

[4, 1, 28, 28]


CNN Block

Conv2d
out_channels = 16
kernel_size  = 3
stride       = 1
padding      = 1

      ↓

ReLU

      ↓

MaxPool2d
kernel_size = 2
stride      = 2


최종 Output Shape은?
""")

predict_model = nn.Sequential(

    nn.Conv2d(
        in_channels=1,
        out_channels=16,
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

predict_out = predict_model(
    x_batch
)

print(
    "실제 Output Shape :",
    predict_out.shape
)

print("""
정답

[4, 16, 14, 14]


이유

Batch
4 → 4

Conv2d
Channel
1 → 16

ReLU
Shape 변화 없음

MaxPool2d
28 × 28
→
14 × 14
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 22. 최종 Shape 표 형태로 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 22. 최종 Shape 정리")
print("=" * 60)

print("""
+------------+-------------------+------------------+
| Layer      | Output Shape      | 역할             |
+------------+-------------------+------------------+
| Input      | [1, 1, 28, 28]   | 입력 이미지      |
| Conv2d     | [1, 8, 28, 28]   | Feature 추출     |
| ReLU       | [1, 8, 28, 28]   | 비선형성 추가    |
| MaxPool2d  | [1, 8, 14, 14]   | 공간 크기 축소   |
+------------+-------------------+------------------+
""")

print("-" * 60)


# ------------------------------------------------------------
# Step 23. 최종 정리
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 23. 최종 정리")
print("=" * 60)

print("""
전체 CNN Block

Input
[1, 1, 28, 28]
       │
       ▼

┌─────────────────────┐
│ Conv2d              │
│ in_channels  = 1    │
│ out_channels = 8    │
│ kernel_size  = 3    │
│ stride       = 1    │
│ padding      = 1    │
└─────────────────────┘

       │
       ▼

[1, 8, 28, 28]

       │
       ▼

     ReLU

       │
       ▼

[1, 8, 28, 28]

       │
       ▼

┌─────────────────────┐
│ MaxPool2d           │
│ kernel_size = 2     │
│ stride      = 2     │
└─────────────────────┘

       │
       ▼

[1, 8, 14, 14]


핵심

1. Conv2d
   → Feature를 추출한다.

2. Conv2d의 out_channels
   → Output Channel 수를 결정한다.

3. ReLU
   → 음수를 0으로 바꾸고
     비선형성을 추가한다.

4. ReLU
   → Tensor Shape은 바꾸지 않는다.

5. MaxPool2d
   → Channel은 유지하면서
     Height와 Width를 줄인다.

6. CNN 코드를 작성할 때는
   각 Layer를 지날 때마다

   [N, C, H, W]

   Shape을 추적한다.
""")

print("=" * 60)
print("Mini 실습 ④ 완료")
print("=" * 60)