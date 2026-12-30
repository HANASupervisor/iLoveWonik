# Mini 실습 ③ — Scaling과 Softmax

import torch

# ---------------------------------
# Step 1. Q, K 준비
# ---------------------------------

Q = torch.tensor([
    [0.12, -0.03,  0.25],
    [0.10,  0.41, -0.18],
    [0.05, -0.22,  0.36],
    [0.28,  0.19, -0.11]
])

K = torch.tensor([
    [-0.21,  0.33,  0.10],
    [ 0.27, -0.14,  0.22],
    [ 0.18,  0.06, -0.31],
    [ 0.11,  0.24,  0.08]
])


# ---------------------------------
# Step 2. Score 계산
# ---------------------------------

score = Q @ K.T

print("=== Score ===")
print(score)

print("Score Shape :", score.shape)


# ---------------------------------
# Step 3. dk 확인
# ---------------------------------

dk = Q.shape[-1]

print("\ndk =", dk)
print("sqrt(dk) =", dk ** 0.5)


# ---------------------------------
# Step 4. Scaling
# ---------------------------------

scaled_score = score / (dk ** 0.5)

print("\n=== Scaled Score ===")
print(scaled_score)

print(
    "Scaled Score Shape :",
    scaled_score.shape
)


# ---------------------------------
# Step 5. Softmax
# ---------------------------------

attention_weight = torch.softmax(
    scaled_score,
    dim=1
)

print("\n=== Attention Weight ===")
print(attention_weight)

print(
    "Attention Weight Shape :",
    attention_weight.shape
)


# ---------------------------------
# Step 6. 각 행의 합 확인
# ---------------------------------

row_sum = attention_weight.sum(dim=1)

print("\n=== Row Sum ===")
print(row_sum)


# ---------------------------------
# Step 7. Q1 Weight 확인
# ---------------------------------

print("\n=== Q1 Attention Weight ===")
print(attention_weight[0])

print(
    "Q1 Weight Sum :",
    attention_weight[0].sum()
)


# ---------------------------------
# Step 8. 가장 큰 Weight 확인
# ---------------------------------

print("\n=== Highest Attention Weight ===")

for i in range(len(Q)):

    key_index = torch.argmax(
        attention_weight[i]
    ).item()

    weight = attention_weight[
        i, key_index
    ].item()

    print(
        f"Q{i+1} → K{key_index+1} "
        f"(Weight = {weight:.4f})"
    )