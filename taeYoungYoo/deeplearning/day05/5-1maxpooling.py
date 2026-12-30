import torch
import torch.nn as nn


# ============================================================
# Mini 실습 ① — Max 값을 찾아보자
# ============================================================

print("=" * 60)
print("Mini 실습 ① — Max 값을 찾아보자")
print("=" * 60)


# ------------------------------------------------------------
# Step 1. Max Pooling 기본 규칙 확인
# ------------------------------------------------------------

print("\n[Step 1] Max Pooling 기본 규칙")
print("""
작은 영역을 본다
      ↓
각 값을 비교한다
      ↓
가장 큰 값을 선택한다
      ↓
대표값 하나만 남긴다
""")


# ------------------------------------------------------------
# Step 2. 문제 ①
# ------------------------------------------------------------

print("=" * 60)
print("[Step 2] 문제 ①")
print("=" * 60)

feature1 = torch.tensor([
    [3.0, 8.0],
    [2.0, 5.0]
])

print("\n입력 Feature Map")
print(feature1)

# 직접 Max 계산
max1 = torch.max(feature1)

print("\n가장 큰 값")
print(max1.item())

print("\n결과")
print(f"Max = {max1.item():.0f}")


# ------------------------------------------------------------
# Step 3. 문제 ②
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 3] 문제 ②")
print("=" * 60)

feature2 = torch.tensor([
    [1.0, 2.0],
    [9.0, 4.0]
])

print("\n입력 Feature Map")
print(feature2)

max2 = torch.max(feature2)

print("\n가장 큰 값")
print(max2.item())

print("\n결과")
print(f"Max = {max2.item():.0f}")


# ------------------------------------------------------------
# Step 4. 추가 문제
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 4] 추가 문제")
print("=" * 60)

problems = [
    [[3, 8], [2, 5]],
    [[1, 2], [9, 4]],
    [[7, 2], [4, 6]],
    [[1, 5], [3, 2]],
    [[4, 6], [8, 3]]
]

for i, problem in enumerate(problems, start=1):

    x = torch.tensor(
        problem,
        dtype=torch.float32
    )

    max_value = torch.max(x)

    print(f"\n문제 {i}")
    print(x)

    print(
        "Max =",
        int(max_value.item())
    )


# ------------------------------------------------------------
# Step 5. Average와 Max Pooling 비교
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 5] Average와 Max 비교")
print("=" * 60)

x = torch.tensor([
    [3.0, 8.0],
    [2.0, 5.0]
])

print("\n입력")
print(x)

average_value = torch.mean(x)
max_value = torch.max(x)

print("\nAverage")
print(average_value.item())

print("\nMax")
print(max_value.item())

print("""
정리

Average
→ 모든 값의 평균

Max
→ 가장 큰 값
""")


# ------------------------------------------------------------
# Step 6. nn.MaxPool2d로 직접 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 6] nn.MaxPool2d로 확인")
print("=" * 60)

# MaxPool2d는 일반적으로
# [Batch, Channel, Height, Width]
# 형태의 Tensor를 입력받는다.

x = torch.tensor([
    [
        [
            [3.0, 8.0],
            [2.0, 5.0]
        ]
    ]
])

print("\nInput Tensor")
print(x)

print("\nInput Shape")
print(x.shape)


pool = nn.MaxPool2d(
    kernel_size=2,
    stride=2
)

output = pool(x)

print("\nPooling Result")
print(output)

print("\nOutput Shape")
print(output.shape)


# ------------------------------------------------------------
# Step 7. 직접 계산 결과와 PyTorch 결과 비교
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 7] 직접 계산 vs PyTorch")
print("=" * 60)

manual_max = torch.max(
    x
)

pytorch_max = output.item()

print(
    "직접 계산 결과 :",
    manual_max.item()
)

print(
    "MaxPool2d 결과:",
    pytorch_max
)

if manual_max.item() == pytorch_max:
    print("\n결과가 같습니다.")
else:
    print("\n결과가 다릅니다.")


# ------------------------------------------------------------
# Step 8. 전체 Feature Map으로 확장
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 8] 전체 Feature Map으로 확장")
print("=" * 60)

feature_map = torch.tensor([
    [
        [
            [1.0, 3.0, 2.0, 4.0],
            [5.0, 2.0, 8.0, 1.0],
            [4.0, 6.0, 3.0, 2.0],
            [2.0, 1.0, 7.0, 9.0]
        ]
    ]
])

print("\nInput Feature Map")
print(feature_map[0, 0])

print("\nInput Shape")
print(feature_map.shape)


output = pool(
    feature_map
)

print("\nMax Pooling Result")
print(output[0, 0])

print("\nOutput Shape")
print(output.shape)


# ------------------------------------------------------------
# Step 9. 영역별 결과 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 9] 영역별 Max 확인")
print("=" * 60)

area1 = feature_map[
    0,
    0,
    0:2,
    0:2
]

area2 = feature_map[
    0,
    0,
    0:2,
    2:4
]

area3 = feature_map[
    0,
    0,
    2:4,
    0:2
]

area4 = feature_map[
    0,
    0,
    2:4,
    2:4
]


areas = [
    area1,
    area2,
    area3,
    area4
]

for i, area in enumerate(
    areas,
    start=1
):

    print(
        f"\n영역 {i}"
    )

    print(area)

    print(
        "Max =",
        torch.max(area).item()
    )


# ------------------------------------------------------------
# Step 10. 최종 정리
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 10] 최종 정리")
print("=" * 60)

print("""
Max Pooling

1. 작은 영역을 본다.
2. 영역 안의 값들을 비교한다.
3. 가장 큰 값을 선택한다.
4. 대표값 하나만 남긴다.

2 × 2
   ↓
 Max
   ↓
1 × 1

전체 Feature Map에서는

4 × 4
   ↓
2 × 2 Max Pooling
   ↓
2 × 2
""")