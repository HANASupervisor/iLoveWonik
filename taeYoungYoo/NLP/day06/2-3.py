import torch


# ============================================================
# 19. Mini 실습 ③ — Score를 바꾸면?
# ============================================================
#
# 핵심 흐름
#
# Score 변경
#     ↓
# Softmax
#     ↓
# Attention Weight 변경
#     ↓
# Weight × Value
#     ↓
# Weighted Sum
#     ↓
# Context Vector 변경
#
# ============================================================


# ------------------------------------------------------------
# Step 1. Token 준비
# ------------------------------------------------------------

tokens = [
    "나는",
    "오늘",
    "영화를",
    "봤다"
]


# ------------------------------------------------------------
# Step 2. Value Vector 준비
# ------------------------------------------------------------
#
# 이번 실습에서는 Score의 영향만 비교하기 위해
# Value Vector는 모든 Case에서 동일하게 사용합니다.
#
# 나는   → [1, 0]
# 오늘   → [0, 1]
# 영화를 → [1, 1]
# 봤다   → [0, 0]
#

values = torch.tensor([
    [1.0, 0.0],   # 나는
    [0.0, 1.0],   # 오늘
    [1.0, 1.0],   # 영화를
    [0.0, 0.0]    # 봤다
])


print("=" * 60)
print("Token / Value Vector")
print("=" * 60)

for token, value in zip(tokens, values):
    print(
        f"{token:4s} → "
        f"{value.tolist()}"
    )


# ============================================================
# Case A
# 기본 Score
# ============================================================

print()
print("=" * 60)
print("Case A — 기본 Score")
print("=" * 60)


# ------------------------------------------------------------
# Step 3. 기본 Attention Score
# ------------------------------------------------------------

scores_a = torch.tensor([
    1.0,   # 나는
    0.8,   # 오늘
    1.0,   # 영화를
    0.7    # 봤다
])


print("\n[Attention Score]")

for token, score in zip(tokens, scores_a):
    print(
        f"{token:4s} : "
        f"{score.item():.1f}"
    )


# ------------------------------------------------------------
# Step 4. Softmax → Attention Weight
# ------------------------------------------------------------

weights_a = torch.softmax(
    scores_a,
    dim=0
)


print("\n[Attention Weight]")

for token, weight in zip(tokens, weights_a):
    print(
        f"{token:4s} : "
        f"{weight.item():.3f}"
    )


# Weight의 합 확인

print(
    "\nWeight Sum :",
    weights_a.sum().item()
)


# ------------------------------------------------------------
# Step 5. Weight × Value
# ------------------------------------------------------------

weighted_a = (
    weights_a.unsqueeze(1)
    * values
)


print("\n[Weight × Value]")

for token, weight, value, weighted in zip(
    tokens,
    weights_a,
    values,
    weighted_a
):
    print(
        f"{token:4s} | "
        f"Weight={weight.item():.3f} | "
        f"Value={value.tolist()} | "
        f"Weighted={weighted.tolist()}"
    )


# ------------------------------------------------------------
# Step 6. Weighted Sum
# ------------------------------------------------------------

context_a = weighted_a.sum(dim=0)


print("\n[Context Vector A]")

print(context_a)


# ============================================================
# Case B
# '영화를' Score 크게 증가
# ============================================================

print()
print("=" * 60)
print("Case B — '영화를' Score 크게 증가")
print("=" * 60)


# ------------------------------------------------------------
# Step 7. Score 변경
# ------------------------------------------------------------

scores_b = torch.tensor([
    0.2,   # 나는
    0.2,   # 오늘
    3.0,   # 영화를 ← 크게 증가
    0.2    # 봤다
])


print("\n[Attention Score]")

for token, score in zip(tokens, scores_b):
    print(
        f"{token:4s} : "
        f"{score.item():.1f}"
    )


# ------------------------------------------------------------
# Step 8. Softmax
# ------------------------------------------------------------

weights_b = torch.softmax(
    scores_b,
    dim=0
)


print("\n[Attention Weight]")

for token, weight in zip(tokens, weights_b):
    print(
        f"{token:4s} : "
        f"{weight.item():.3f}"
    )


print(
    "\nWeight Sum :",
    weights_b.sum().item()
)


# ------------------------------------------------------------
# Step 9. Weight × Value
# ------------------------------------------------------------

weighted_b = (
    weights_b.unsqueeze(1)
    * values
)


print("\n[Weight × Value]")

for token, weight, value, weighted in zip(
    tokens,
    weights_b,
    values,
    weighted_b
):
    print(
        f"{token:4s} | "
        f"Weight={weight.item():.3f} | "
        f"Value={value.tolist()} | "
        f"Weighted={weighted.tolist()}"
    )


# ------------------------------------------------------------
# Step 10. Context Vector
# ------------------------------------------------------------

context_b = weighted_b.sum(dim=0)


print("\n[Context Vector B]")

print(context_b)


# ============================================================
# Case C
# '영화를' Score 크게 감소
# ============================================================

print()
print("=" * 60)
print("Case C — '영화를' Score 크게 감소")
print("=" * 60)


# ------------------------------------------------------------
# Step 11. Score 변경
# ------------------------------------------------------------

scores_c = torch.tensor([
    1.0,    # 나는
    1.0,    # 오늘
    -2.0,   # 영화를 ← 크게 감소
    1.0     # 봤다
])


print("\n[Attention Score]")

for token, score in zip(tokens, scores_c):
    print(
        f"{token:4s} : "
        f"{score.item():.1f}"
    )


# ------------------------------------------------------------
# Step 12. Softmax
# ------------------------------------------------------------

weights_c = torch.softmax(
    scores_c,
    dim=0
)


print("\n[Attention Weight]")

for token, weight in zip(tokens, weights_c):
    print(
        f"{token:4s} : "
        f"{weight.item():.3f}"
    )


print(
    "\nWeight Sum :",
    weights_c.sum().item()
)


# ------------------------------------------------------------
# Step 13. Weight × Value
# ------------------------------------------------------------

weighted_c = (
    weights_c.unsqueeze(1)
    * values
)


print("\n[Weight × Value]")

for token, weight, value, weighted in zip(
    tokens,
    weights_c,
    values,
    weighted_c
):
    print(
        f"{token:4s} | "
        f"Weight={weight.item():.3f} | "
        f"Value={value.tolist()} | "
        f"Weighted={weighted.tolist()}"
    )


# ------------------------------------------------------------
# Step 14. Context Vector
# ------------------------------------------------------------

context_c = weighted_c.sum(dim=0)


print("\n[Context Vector C]")

print(context_c)


# ============================================================
# Step 15.
# A / B / C 결과 비교
# ============================================================

print()
print("=" * 60)
print("A / B / C 결과 비교")
print("=" * 60)


cases = [
    (
        "A. 기본 Score",
        scores_a,
        weights_a,
        context_a
    ),
    (
        "B. 영화를 Score ↑",
        scores_b,
        weights_b,
        context_b
    ),
    (
        "C. 영화를 Score ↓",
        scores_c,
        weights_c,
        context_c
    )
]


for name, scores, weights, context in cases:

    print()
    print("-" * 60)
    print(name)
    print("-" * 60)

    for token, score, weight in zip(
        tokens,
        scores,
        weights
    ):
        print(
            f"{token:4s} | "
            f"Score={score.item():5.1f} | "
            f"Weight={weight.item():.3f}"
        )

    print(
        "Context Vector =",
        [
            round(x, 3)
            for x in context.tolist()
        ]
    )


# ============================================================
# Step 16.
# 가장 높은 Attention Weight 확인
# ============================================================

print()
print("=" * 60)
print("가장 높은 Attention Weight 비교")
print("=" * 60)


for name, scores, weights, context in cases:

    max_index = torch.argmax(weights).item()

    print(
        f"{name:20s} → "
        f"{tokens[max_index]} "
        f"(Weight={weights[max_index].item():.3f})"
    )


# ============================================================
# Step 17.
# 함수로 Attention 계산하기
# ============================================================

def run_attention(scores):

    # 1. Score → Softmax
    weights = torch.softmax(
        scores,
        dim=0
    )

    # 2. Weight × Value
    weighted_values = (
        weights.unsqueeze(1)
        * values
    )

    # 3. Weighted Sum
    context_vector = (
        weighted_values.sum(dim=0)
    )

    return (
        weights,
        weighted_values,
        context_vector
    )


# ============================================================
# Step 18.
# 함수 사용
# ============================================================

print()
print("=" * 60)
print("run_attention() 함수 사용")
print("=" * 60)


test_scores = torch.tensor([
    1.0,
    0.8,
    1.0,
    0.7
])


test_weights, test_weighted, test_context = (
    run_attention(test_scores)
)


print("\nScores")
print(test_scores)

print("\nWeights")
print(test_weights)

print("\nWeighted Values")
print(test_weighted)

print("\nContext Vector")
print(test_context)


# ============================================================
# Challenge 1
# '오늘'에 Attention 집중
# ============================================================

print()
print("=" * 60)
print("Challenge 1 — '오늘'에 집중")
print("=" * 60)


scores_today = torch.tensor([
    0.2,
    3.0,   # 오늘
    0.2,
    0.2
])


weights_today, _, context_today = (
    run_attention(scores_today)
)


for token, weight in zip(
    tokens,
    weights_today
):
    print(
        f"{token:4s} → "
        f"{weight.item():.3f}"
    )


print(
    "Context Vector =",
    context_today
)


# ============================================================
# Challenge 2
# '나는'에 Attention 집중
# ============================================================

print()
print("=" * 60)
print("Challenge 2 — '나는'에 집중")
print("=" * 60)


scores_i = torch.tensor([
    3.0,   # 나는
    0.2,
    0.2,
    0.2
])


weights_i, _, context_i = (
    run_attention(scores_i)
)


for token, weight in zip(
    tokens,
    weights_i
):
    print(
        f"{token:4s} → "
        f"{weight.item():.3f}"
    )


print(
    "Context Vector =",
    context_i
)


# ============================================================
# Challenge 3
# 모든 Score 동일
# ============================================================

print()
print("=" * 60)
print("Challenge 3 — 모든 Score 동일")
print("=" * 60)


scores_equal = torch.tensor([
    1.0,
    1.0,
    1.0,
    1.0
])


weights_equal, _, context_equal = (
    run_attention(scores_equal)
)


for token, weight in zip(
    tokens,
    weights_equal
):
    print(
        f"{token:4s} → "
        f"{weight.item():.3f}"
    )


print(
    "Weight Sum =",
    weights_equal.sum().item()
)

print(
    "Context Vector =",
    context_equal
)
