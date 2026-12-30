# Mini 실습 ① — Softmax로 Weight 만들기

import torch

# ---------------------------------
# 1. Token 준비
# ---------------------------------

tokens = ["나는", "오늘", "영화를", "봤다"]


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
# 3. Softmax
# ---------------------------------

weights = torch.softmax(scores, dim=0)


# ---------------------------------
# 4. 결과 출력
# ---------------------------------

print("-" * 35)
print("Token      Score      Weight")
print("-" * 35)

for token, score, weight in zip(tokens, scores, weights):

    print(
        f"{token:<8}"
        f"{score.item():<11.2f}"
        f"{weight.item():.3f}"
    )


# ---------------------------------
# 5. Weight 합 확인
# ---------------------------------

print("-" * 35)

print(
    f"Weight Sum = "
    f"{weights.sum().item():.3f}"
)


# ---------------------------------
# 6. 가장 큰 Weight 확인
# ---------------------------------

max_index = torch.argmax(weights)

print(
    "가장 큰 Weight의 Token =",
    tokens[max_index.item()]
)

print(
    "Attention Weight =",
    round(weights[max_index].item(), 3)
)