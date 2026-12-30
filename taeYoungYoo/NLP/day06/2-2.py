# Mini 실습 ② — Weighted Sum 직접 계산

import torch


# ---------------------------------
# 1. Token
# ---------------------------------

tokens = [
    "나는",
    "오늘",
    "영화를",
    "봤다"
]


# ---------------------------------
# 2. Attention Score
# ---------------------------------

scores = torch.tensor([
    1.2,
    0.5,
    2.0,
    0.3
])


# ---------------------------------
# 3. Softmax → Attention Weight
# ---------------------------------

weights = torch.softmax(scores, dim=0)
print(weights)

# ---------------------------------
# 4. Value Vector
# ---------------------------------

values = torch.tensor([
    [1.0, 0.0],
    [0.0, 1.0],
    [1.0, 1.0],
    [0.0, 0.0]
])


# ---------------------------------
# 5. Weight × Value
# ---------------------------------

weighted_values = (
    weights.unsqueeze(1) * values
)


# ---------------------------------
# 6. Token별 결과 확인
# ---------------------------------

print("=== Weighted Value ===")

for token, weight, value, weighted in zip(
    tokens,
    weights,
    values,
    weighted_values
):

    print(
        f"{token:4s} | "
        f"Weight={weight.item():.3f} | "
        f"Value={value.tolist()} | "
        f"Weighted={weighted.tolist()}"
    )


# ---------------------------------
# 7. Weighted Sum
# ---------------------------------

context_vector = weighted_values.sum(dim=0)


# ---------------------------------
# 8. 최종 결과
# ---------------------------------

print()
print("Context Vector :")
print(context_vector)