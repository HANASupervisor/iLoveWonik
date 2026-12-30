# Mini 실습 ③ — Linear를 안 바꾸면?

import torch
import torch.nn as nn


# ============================================================
# 1. 공통 입력 데이터 준비
# ============================================================

# Batch Size = 4
# Channel = 1
# Height = 28
# Width = 28

x = torch.randn(
    4,
    1,
    28,
    28
)

print()
print("=" * 70)
print("Input Tensor")
print("=" * 70)

print(
    "Input Shape:",
    x.shape
)


# ============================================================
# 2. 정상 모델
# out_channels = 8
# Linear = 1568 → 10
# ============================================================

class SimpleCNN(nn.Module):

    def __init__(self):
        super().__init__()

        # ----------------------------------------------------
        # Conv2d
        #
        # [B, 1, 28, 28]
        #       ↓
        # [B, 8, 28, 28]
        # ----------------------------------------------------
        self.conv = nn.Conv2d(
            in_channels=1,
            out_channels=8,
            kernel_size=3,
            stride=1,
            padding=1
        )

        self.relu = nn.ReLU()

        # ----------------------------------------------------
        # MaxPool2d
        #
        # [B, 8, 28, 28]
        #       ↓
        # [B, 8, 14, 14]
        # ----------------------------------------------------
        self.pool = nn.MaxPool2d(
            kernel_size=2,
            stride=2
        )

        self.flatten = nn.Flatten(
            start_dim=1
        )

        # ----------------------------------------------------
        # 정상적인 Linear
        #
        # 8 × 14 × 14
        # = 1568
        #
        # [B, 1568]
        #      ↓
        # [B, 10]
        # ----------------------------------------------------
        self.fc = nn.Linear(
            8 * 14 * 14,
            10
        )

    def forward(self, x):

        print("Input     :", x.shape)

        x = self.conv(x)
        print("Conv2d    :", x.shape)

        x = self.relu(x)
        print("ReLU      :", x.shape)

        x = self.pool(x)
        print("MaxPool2d :", x.shape)

        x = self.flatten(x)
        print("Flatten   :", x.shape)

        x = self.fc(x)
        print("Linear    :", x.shape)

        return x


# ============================================================
# 3. 정상 모델 실행
# ============================================================

print()
print()
print("#" * 70)
print("실습 1 : 정상 모델")
print("#" * 70)

normal_model = SimpleCNN()

normal_output = normal_model(x)

print()
print(
    "Final Output:",
    normal_output.shape
)


# ============================================================
# 4. 정상 모델 Shape 정리
# ============================================================

print()
print("-" * 70)
print("정상 모델 Shape 흐름")
print("-" * 70)

print(
    """
Input
[4, 1, 28, 28]

        ↓ Conv2d

[4, 8, 28, 28]

        ↓ ReLU

[4, 8, 28, 28]

        ↓ MaxPool2d

[4, 8, 14, 14]

        ↓ Flatten

[4, 1568]

        ↓ Linear(1568, 10)

[4, 10]
"""
)


# ============================================================
# 5. 잘못된 모델
#
# Conv2d의 out_channels는 16으로 변경
# 하지만 Linear는 기존 1568 그대로 유지
# ============================================================

class WrongCNN(nn.Module):

    def __init__(self):
        super().__init__()

        # ----------------------------------------------------
        # out_channels를 8 → 16으로 변경
        #
        # [B, 1, 28, 28]
        #       ↓
        # [B, 16, 28, 28]
        # ----------------------------------------------------
        self.conv = nn.Conv2d(
            in_channels=1,
            out_channels=16,
            kernel_size=3,
            stride=1,
            padding=1
        )

        self.relu = nn.ReLU()

        self.pool = nn.MaxPool2d(
            kernel_size=2,
            stride=2
        )

        self.flatten = nn.Flatten(
            start_dim=1
        )

        # ----------------------------------------------------
        # 일부러 잘못 설정
        #
        # 실제 Flatten 결과:
        #
        # 16 × 14 × 14
        # = 3136
        #
        # 하지만 Linear는 여전히
        # 1568개의 입력을 기대
        # ----------------------------------------------------
        self.fc = nn.Linear(
            8 * 14 * 14,
            10
        )

    def forward(self, x):

        print("Input     :", x.shape)

        x = self.conv(x)
        print("Conv2d    :", x.shape)

        x = self.relu(x)
        print("ReLU      :", x.shape)

        x = self.pool(x)
        print("MaxPool2d :", x.shape)

        x = self.flatten(x)
        print("Flatten   :", x.shape)

        print()
        print(
            "Linear가 기대하는 입력 Feature:",
            self.fc.in_features
        )

        print(
            "실제 Flatten Feature:",
            x.shape[1]
        )

        # 여기서 Shape Mismatch 발생
        x = self.fc(x)

        return x


# ============================================================
# 6. 잘못된 모델 실행
# ============================================================

print()
print()
print("#" * 70)
print("실습 2 : 일부러 Shape Error 만들기")
print("#" * 70)

wrong_model = WrongCNN()

try:

    wrong_output = wrong_model(x)

except RuntimeError as error:

    print()
    print("=" * 70)
    print("RuntimeError 발생")
    print("=" * 70)

    print(error)


# ============================================================
# 7. 오류 원인 계산
# ============================================================

print()
print()
print("#" * 70)
print("실습 3 : 오류 원인 분석")
print("#" * 70)

actual_channels = 16
height = 14
width = 14

actual_features = (
    actual_channels
    * height
    * width
)

expected_channels = 8

expected_features = (
    expected_channels
    * height
    * width
)

print()

print(
    "실제 Feature 계산:"
)

print(
    f"{actual_channels}"
    f" × {height}"
    f" × {width}"
    f" = {actual_features}"
)

print()

print(
    "Linear가 기대하는 Feature:"
)

print(
    f"{expected_channels}"
    f" × {height}"
    f" × {width}"
    f" = {expected_features}"
)

print()

print(
    "Shape 비교:"
)

print(
    f"실제 입력 = {actual_features}"
)

print(
    f"Linear 기대 입력 = {expected_features}"
)

print()

print(
    f"{actual_features}"
    f" != "
    f"{expected_features}"
)

print()

print(
    "따라서 Linear Layer에서 "
    "Shape Mismatch가 발생합니다."
)


# ============================================================
# 8. Shape 흐름으로 오류 확인
# ============================================================

print()
print("-" * 70)
print("잘못된 모델 Shape 흐름")
print("-" * 70)

print(
    """
Input
[4, 1, 28, 28]

        ↓ Conv2d
        out_channels = 16

[4, 16, 28, 28]

        ↓ ReLU

[4, 16, 28, 28]

        ↓ MaxPool2d

[4, 16, 14, 14]

        ↓ Flatten

[4, 3136]

        ↓

Linear(1568, 10)

        ❌

실제 입력 Feature = 3136
Linear 기대 입력 = 1568
"""
)


# ============================================================
# 9. 수정된 모델
# ============================================================

class CorrectCNN(nn.Module):

    def __init__(self):
        super().__init__()

        self.conv = nn.Conv2d(
            in_channels=1,
            out_channels=16,
            kernel_size=3,
            stride=1,
            padding=1
        )

        self.relu = nn.ReLU()

        self.pool = nn.MaxPool2d(
            kernel_size=2,
            stride=2
        )

        self.flatten = nn.Flatten(
            start_dim=1
        )

        # ----------------------------------------------------
        # 수정
        #
        # 16 × 14 × 14
        # = 3136
        # ----------------------------------------------------
        self.fc = nn.Linear(
            16 * 14 * 14,
            10
        )

    def forward(self, x):

        print("Input     :", x.shape)

        x = self.conv(x)
        print("Conv2d    :", x.shape)

        x = self.relu(x)
        print("ReLU      :", x.shape)

        x = self.pool(x)
        print("MaxPool2d :", x.shape)

        x = self.flatten(x)
        print("Flatten   :", x.shape)

        x = self.fc(x)
        print("Linear    :", x.shape)

        return x


# ============================================================
# 10. 수정 모델 실행
# ============================================================

print()
print()
print("#" * 70)
print("실습 4 : Linear 수정 후 정상 실행")
print("#" * 70)

correct_model = CorrectCNN()

correct_output = correct_model(x)

print()
print(
    "Final Output:",
    correct_output.shape
)


# ============================================================
# 11. 수정된 Shape 흐름
# ============================================================

print()
print("-" * 70)
print("수정 모델 Shape 흐름")
print("-" * 70)

print(
    """
Input
[4, 1, 28, 28]

        ↓ Conv2d

[4, 16, 28, 28]

        ↓ ReLU

[4, 16, 28, 28]

        ↓ MaxPool2d

[4, 16, 14, 14]

        ↓ Flatten

[4, 3136]

        ↓ Linear(3136, 10)

[4, 10]
"""
)


# ============================================================
# 12. Wrong vs Correct 비교
# ============================================================

print()
print()
print("=" * 70)
print("Wrong Model vs Correct Model")
print("=" * 70)

print(
    """
Wrong Model

Conv2d
out_channels = 16

Pooling Output
[4, 16, 14, 14]

Flatten
[4, 3136]

Linear
Linear(1568, 10)

결과
❌ Shape Error


Correct Model

Conv2d
out_channels = 16

Pooling Output
[4, 16, 14, 14]

Flatten
[4, 3136]

Linear
Linear(3136, 10)

결과
✅ 정상 실행
"""
)


# ============================================================
# 13. 확장 실습
# out_channels = 32
#
# Linear를 일부러 3136으로 그대로 유지
# ============================================================

class WrongCNN32(nn.Module):

    def __init__(self):
        super().__init__()

        self.conv = nn.Conv2d(
            in_channels=1,
            out_channels=32,
            kernel_size=3,
            stride=1,
            padding=1
        )

        self.relu = nn.ReLU()

        self.pool = nn.MaxPool2d(
            kernel_size=2,
            stride=2
        )

        self.flatten = nn.Flatten()

        # ----------------------------------------------------
        # 일부러 이전 값 그대로 유지
        #
        # 실제 Feature:
        # 32 × 14 × 14 = 6272
        #
        # Linear 기대:
        # 3136
        # ----------------------------------------------------
        self.fc = nn.Linear(
            3136,
            10
        )

    def forward(self, x):

        print("Input     :", x.shape)

        x = self.conv(x)
        print("Conv2d    :", x.shape)

        x = self.relu(x)

        x = self.pool(x)
        print("MaxPool2d :", x.shape)

        x = self.flatten(x)
        print("Flatten   :", x.shape)

        print()

        print(
            "실제 Feature:",
            x.shape[1]
        )

        print(
            "Linear 기대 Feature:",
            self.fc.in_features
        )

        x = self.fc(x)

        return x


# ============================================================
# 14. out_channels = 32 오류 실행
# ============================================================

print()
print()
print("#" * 70)
print("확장 실습 : out_channels = 32")
print("#" * 70)

wrong_model_32 = WrongCNN32()

try:

    output_32 = wrong_model_32(x)

except RuntimeError as error:

    print()
    print("=" * 70)
    print("예상대로 Shape Error 발생")
    print("=" * 70)

    print(error)


# ============================================================
# 15. out_channels = 32 계산
# ============================================================

flatten_32 = (
    32
    * 14
    * 14
)

print()

print(
    "32 × 14 × 14 =",
    flatten_32
)

print()

print(
    "정상적인 Linear:"
)

print(
    f"nn.Linear({flatten_32}, 10)"
)


# ============================================================
# 16. Debugging 절차
# ============================================================

print()
print()
print("=" * 70)
print("CNN Shape Error Debugging 순서")
print("=" * 70)

print(
    """
1. 오류가 발생한 Layer 확인

        ↓

2. 직전 Tensor Shape 출력

        print(x.shape)

        ↓

3. 다음 Layer가 기대하는
   Input Shape 확인

        ↓

4. 실제 Shape과
   기대 Shape 비교

        ↓

5. Layer 설정 수정
"""
)


# ============================================================
# 17. 핵심 관계 정리
# ============================================================

print()
print("=" * 70)
print("핵심 관계")
print("=" * 70)

print(
    """
out_channels = 8

[4, 8, 14, 14]
        ↓
Flatten
        ↓
[4, 1568]
        ↓
Linear(1568, 10)


out_channels = 16

[4, 16, 14, 14]
        ↓
Flatten
        ↓
[4, 3136]
        ↓
Linear(3136, 10)


out_channels = 32

[4, 32, 14, 14]
        ↓
Flatten
        ↓
[4, 6272]
        ↓
Linear(6272, 10)
"""
)
