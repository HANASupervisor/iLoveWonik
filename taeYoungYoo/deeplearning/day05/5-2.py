import torch
import torch.nn as nn


# ============================================================
# Mini 실습 ② — 전체 Feature Map 줄이기
# ============================================================

print("=" * 60)
print("Mini 실습 ② — 전체 Feature Map 줄이기")
print("=" * 60)


# ------------------------------------------------------------
# Step 1. 4 × 4 Feature Map 생성
# ------------------------------------------------------------

feature_map = torch.tensor([
    [1.0, 3.0, 2.0, 4.0],
    [5.0, 2.0, 8.0, 1.0],
    [4.0, 6.0, 3.0, 2.0],
    [2.0, 1.0, 7.0, 9.0]
])

print("\n[Step 1] Input Feature Map")
print(feature_map)

print("\n2차원 Shape:")
print(feature_map.shape)

print("""
예상

Input
4 × 4

        ↓
2 × 2 Max Pooling

Output
2 × 2
""")


# ------------------------------------------------------------
# Step 2. 첫 번째 2 × 2 영역
# ------------------------------------------------------------

print("=" * 60)
print("[Step 2] 첫 번째 영역 — 왼쪽 위")
print("=" * 60)

area1 = feature_map[
    0:2,
    0:2
]

print("\n영역 ①")
print(area1)

max1 = torch.max(area1)

print("\nMax:")
print(max1.item())


# ------------------------------------------------------------
# Step 3. 두 번째 2 × 2 영역
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 3] 두 번째 영역 — 오른쪽 위")
print("=" * 60)

area2 = feature_map[
    0:2,
    2:4
]

print("\n영역 ②")
print(area2)

max2 = torch.max(area2)

print("\nMax:")
print(max2.item())


# ------------------------------------------------------------
# Step 4. 세 번째 2 × 2 영역
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 4] 세 번째 영역 — 왼쪽 아래")
print("=" * 60)

area3 = feature_map[
    2:4,
    0:2
]

print("\n영역 ③")
print(area3)

max3 = torch.max(area3)

print("\nMax:")
print(max3.item())


# ------------------------------------------------------------
# Step 5. 네 번째 2 × 2 영역
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 5] 네 번째 영역 — 오른쪽 아래")
print("=" * 60)

area4 = feature_map[
    2:4,
    2:4
]

print("\n영역 ④")
print(area4)

max4 = torch.max(area4)

print("\nMax:")
print(max4.item())


# ------------------------------------------------------------
# Step 6. 직접 계산한 결과 Feature Map 만들기
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 6] 직접 계산한 Output Feature Map")
print("=" * 60)

manual_output = torch.tensor([
    [
        max1.item(),
        max2.item()
    ],
    [
        max3.item(),
        max4.item()
    ]
])

print("\n영역별 Max")

print("영역 ① →", max1.item())
print("영역 ② →", max2.item())
print("영역 ③ →", max3.item())
print("영역 ④ →", max4.item())

print("\nManual Output")
print(manual_output)

print("\nOutput Shape")
print(manual_output.shape)


# ------------------------------------------------------------
# Step 7. nn.MaxPool2d 사용 준비
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 7] PyTorch MaxPool2d 준비")
print("=" * 60)

print("""
nn.MaxPool2d(
    kernel_size=2,
    stride=2
)

kernel_size = 2
→ 2 × 2 영역을 확인

stride = 2
→ 두 칸씩 이동
""")


pool = nn.MaxPool2d(
    kernel_size=2,
    stride=2
)


# ------------------------------------------------------------
# Step 8. [N, C, H, W] 형태로 변환
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 8] Batch와 Channel 차원 추가")
print("=" * 60)

print("\n현재 Shape")
print(feature_map.shape)

# 기존
# [H, W]
#
# 변경
# [N, C, H, W]

x = feature_map.unsqueeze(0).unsqueeze(0)

print("\n변환 후 Shape")
print(x.shape)

print("""
Shape 의미

[1, 1, 4, 4]

 ↓  ↓  ↓  ↓

 N  C  H  W

Batch   = 1
Channel = 1
Height  = 4
Width   = 4
""")


# ------------------------------------------------------------
# Step 9. Max Pooling 적용
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 9] MaxPool2d 적용")
print("=" * 60)

output = pool(x)

print("\nInput Tensor")
print(x)

print("\nPooling Output")
print(output)


# ------------------------------------------------------------
# Step 10. Input / Output Shape 비교
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 10] Shape 비교")
print("=" * 60)

print(
    "Input Shape :",
    x.shape
)

print(
    "Output Shape:",
    output.shape
)

print("""
Shape 변화

Before
[1, 1, 4, 4]

        ↓
    MaxPool2d(2)

After
[1, 1, 2, 2]
""")


# ------------------------------------------------------------
# Step 11. 실제 2 × 2 결과만 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 11] 실제 Output Feature Map")
print("=" * 60)

output_2d = output[
    0,
    0
]

print(output_2d)

print("""
예상 결과

5   8
6   9
""")


# ------------------------------------------------------------
# Step 12. 직접 계산과 PyTorch 결과 비교
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 12] 직접 계산 vs PyTorch")
print("=" * 60)

print("\n직접 계산")
print(manual_output)

print("\nPyTorch")
print(output_2d)

is_same = torch.equal(
    manual_output,
    output_2d
)

print("\n같은 결과인가?")
print(is_same)


if is_same:
    print(
        "직접 계산한 결과와 "
        "MaxPool2d 결과가 같습니다."
    )
else:
    print(
        "두 결과가 다릅니다."
    )


# ------------------------------------------------------------
# Step 13. Height / Width 변화 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 13] Height / Width 변화")
print("=" * 60)

input_height = x.shape[2]
input_width = x.shape[3]

output_height = output.shape[2]
output_width = output.shape[3]

print(
    "Height:",
    input_height,
    "→",
    output_height
)

print(
    "Width :",
    input_width,
    "→",
    output_width
)


# ------------------------------------------------------------
# Step 14. 데이터 개수 비교
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 14] 공간 데이터 개수 비교")
print("=" * 60)

input_count = (
    input_height
    * input_width
)

output_count = (
    output_height
    * output_width
)

print(
    "Pooling 전:",
    input_count,
    "개"
)

print(
    "Pooling 후:",
    output_count,
    "개"
)

print("""
4 × 4 = 16개

       ↓

2 × 2 = 4개
""")


# ------------------------------------------------------------
# Step 15. 각 Pooling Window 다시 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 15] Pooling Window 확인")
print("=" * 60)

areas = [
    area1,
    area2,
    area3,
    area4
]

for index, area in enumerate(
    areas,
    start=1
):

    print(
        f"\n영역 {index}"
    )

    print(area)

    print(
        "Max =",
        torch.max(area).item()
    )


# ------------------------------------------------------------
# Step 16. 최종 정리
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("[Step 16] 최종 정리")
print("=" * 60)

print("""
Input Feature Map

1   3   2   4
5   2   8   1
4   6   3   2
2   1   7   9

        ↓

2 × 2 영역마다 Max 선택

영역 ① → 5
영역 ② → 8
영역 ③ → 6
영역 ④ → 9

        ↓

Output Feature Map

5   8
6   9


Shape 변화

[1, 1, 4, 4]

        ↓
   MaxPool2d(2)

[1, 1, 2, 2]


핵심

Max Pooling은
각 작은 영역의 최대값을 선택하여
Feature Map의 공간 크기를 줄인다.
""")