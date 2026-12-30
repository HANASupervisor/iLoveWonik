# Mini 실습 ③ — 잘못된 Head 수

import torch
import torch.nn as nn


# ============================================================
# Mini 실습 ③ — 잘못된 Head 수
#
# 핵심 질문
# embed_dim=512인데 num_heads=7로 설정하면
# 왜 Multi-Head Attention을 만들 수 없을까?
#
# 핵심 조건
# embed_dim % num_heads == 0
# ============================================================


# ------------------------------------------------------------
# Step 1. 정상적인 설정 확인
# ------------------------------------------------------------

print("=" * 60)
print("Step 1. 정상적인 Head 수")
print("=" * 60)

embed_dim = 512
num_heads = 8

print("embed_dim :", embed_dim)
print("num_heads :", num_heads)
print("head_dim  :", embed_dim // num_heads)

mha = nn.MultiheadAttention(
    embed_dim=embed_dim,
    num_heads=num_heads,
    batch_first=True
)

print("Multi-Head Attention 생성 완료!")

# 예상
# embed_dim : 512
# num_heads : 8
# head_dim  : 64
# Multi-Head Attention 생성 완료!


# ------------------------------------------------------------
# Step 2. 잘못된 Head 수 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 2. 잘못된 Head 수")
print("=" * 60)

embed_dim = 512
num_heads = 7

print("embed_dim :", embed_dim)
print("num_heads :", num_heads)

print(
    "embed_dim / num_heads :",
    embed_dim / num_heads
)

# 512 / 7은 정수가 아님
#
# 약 73.14...
#
# 따라서 각 Head를 동일한 정수 차원으로
# 나눌 수 없음


# ------------------------------------------------------------
# Step 3. 실제 오류 발생시키기
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 3. 실제 오류 확인")
print("=" * 60)

try:

    mha_wrong = nn.MultiheadAttention(
        embed_dim=512,
        num_heads=7,
        batch_first=True
    )

except (AssertionError, ValueError) as e:

    print("오류 발생!")
    print("오류 메시지:")
    print(e)


# PyTorch 버전에 따라 오류 표현은 조금 다를 수 있음
#
# 핵심 내용:
#
# embed_dim must be divisible by num_heads


# ------------------------------------------------------------
# Step 4. 오류 원인 계산
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 4. 오류 원인 분석")
print("=" * 60)

embed_dim = 512
num_heads = 7

head_dim = embed_dim / num_heads

print("Embedding Dimension :", embed_dim)
print("Number of Heads     :", num_heads)
print("Head Dimension      :", head_dim)

print()
print("512 / 7 =", head_dim)

# 결과
#
# 512 / 7 ≈ 73.14
#
# 각 Head Dimension을 동일한 정수 크기로
# 구성할 수 없음


# ------------------------------------------------------------
# Step 5. 나머지 연산으로 확인
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 5. 나머지 연산으로 확인")
print("=" * 60)

embed_dim = 512
num_heads = 7

remainder = embed_dim % num_heads

print("embed_dim :", embed_dim)
print("num_heads :", num_heads)
print("나머지     :", remainder)

if remainder == 0:
    print("사용 가능한 Head 수입니다.")
else:
    print("사용할 수 없는 Head 수입니다.")

# 핵심 조건
#
# embed_dim % num_heads == 0


# ------------------------------------------------------------
# Step 6. 여러 Head 수 비교
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 6. 여러 Head 수 비교")
print("=" * 60)

embed_dim = 512

head_candidates = [
    1,
    2,
    4,
    7,
    8,
    16
]

for num_heads in head_candidates:

    remainder = embed_dim % num_heads

    print(
        f"num_heads={num_heads:2d} | "
        f"나머지={remainder}"
    )


# 예상 결과
#
# num_heads= 1 | 나머지=0
# num_heads= 2 | 나머지=0
# num_heads= 4 | 나머지=0
# num_heads= 7 | 나머지=1
# num_heads= 8 | 나머지=0
# num_heads=16 | 나머지=0


# ------------------------------------------------------------
# Step 7. 사용 가능 여부 + Head Dimension 출력
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 7. Head Dimension 비교")
print("=" * 60)

embed_dim = 512

for num_heads in head_candidates:

    if embed_dim % num_heads == 0:

        head_dim = embed_dim // num_heads

        print(
            f"Head={num_heads:2d} → "
            f"사용 가능 | "
            f"head_dim={head_dim}"
        )

    else:

        print(
            f"Head={num_heads:2d} → "
            f"사용 불가 | "
            f"512 / {num_heads} = "
            f"{512 / num_heads:.2f}"
        )


# 예상 결과
#
# Head= 1 → 사용 가능 | head_dim=512
# Head= 2 → 사용 가능 | head_dim=256
# Head= 4 → 사용 가능 | head_dim=128
# Head= 7 → 사용 불가 | 512 / 7 = 73.14
# Head= 8 → 사용 가능 | head_dim=64
# Head=16 → 사용 가능 | head_dim=32


# ------------------------------------------------------------
# Step 8. 올바른 Head 수로 수정
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 8. 올바른 Head 수로 수정")
print("=" * 60)

embed_dim = 512
num_heads = 4

head_dim = embed_dim // num_heads

print("embed_dim :", embed_dim)
print("num_heads :", num_heads)
print("head_dim  :", head_dim)

mha = nn.MultiheadAttention(
    embed_dim=embed_dim,
    num_heads=num_heads,
    batch_first=True
)

print("정상 생성 완료!")

# 512 / 4 = 128
#
# Head 1 → 128
# Head 2 → 128
# Head 3 → 128
# Head 4 → 128
#
# 4 × 128 = 512


# ------------------------------------------------------------
# Step 9. 실제 Input Tensor 생성
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 9. Input Tensor 생성")
print("=" * 60)

batch_size = 2
seq_len = 5
embed_dim = 512
num_heads = 8

x = torch.randn(
    batch_size,
    seq_len,
    embed_dim
)

print("Input Shape :", x.shape)

# 예상
#
# torch.Size([2, 5, 512])
#
# [B, S, E]
#
# B = 2
# S = 5
# E = 512


# ------------------------------------------------------------
# Step 10. Multi-Head Attention 생성
# ------------------------------------------------------------

mha = nn.MultiheadAttention(
    embed_dim=embed_dim,
    num_heads=num_heads,
    batch_first=True
)

head_dim = embed_dim // num_heads

print("num_heads :", num_heads)
print("head_dim  :", head_dim)


# ------------------------------------------------------------
# Step 11. Self-Attention 실행
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 10. Self-Attention 실행")
print("=" * 60)

output, attn_weights = mha(
    x,
    x,
    x
)

print("Input Shape :", x.shape)
print("Output Shape:", output.shape)
print("Weight Shape:", attn_weights.shape)


# 예상 결과
#
# Input Shape :
# torch.Size([2, 5, 512])
#
# Output Shape:
# torch.Size([2, 5, 512])
#
# Weight Shape:
# torch.Size([2, 5, 5])


# ------------------------------------------------------------
# Step 12. 최종 Shape 해석
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("Step 11. Shape 해석")
print("=" * 60)

print("""
Input
[B, S, E]
[2, 5, 512]

        ↓

Multi-Head Attention

embed_dim = 512
num_heads = 8

        ↓

head_dim = 512 / 8
         = 64

        ↓

8개의 Head

        ↓

Concat + Linear

        ↓

Output
[B, S, E]
[2, 5, 512]

Attention Weight
[B, S, S]
[2, 5, 5]
""")


# ------------------------------------------------------------
# Step 13. 최종 Check
# ------------------------------------------------------------

print("=" * 60)
print("최종 Check")
print("=" * 60)

embed_dim = 512

test_heads = [
    1,
    2,
    4,
    7,
    8,
    16
]

for num_heads in test_heads:

    print(f"\nnum_heads = {num_heads}")

    if embed_dim % num_heads == 0:

        head_dim = embed_dim // num_heads

        print("결과     : 사용 가능")
        print("head_dim :", head_dim)

    else:

        print("결과     : 사용 불가")
        print(
            "이유     : embed_dim이 "
            "num_heads로 나누어지지 않음"
        )

