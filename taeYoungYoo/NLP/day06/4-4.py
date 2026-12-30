# Mini 실습 ④ — Attention Output

import torch

# ---------------------------------
# Step 1. Q, K, V 준비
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

V = torch.tensor([
    [1.0, 0.0, 0.0],
    [0.0, 1.0, 0.0],
    [0.0, 0.0, 1.0],
    [0.5, 0.5, 0.0]
])


# ---------------------------------
# Step 2. Shape 확인
# ---------------------------------

print("Q Shape :", Q.shape)
print("K Shape :", K.shape)
print("V Shape :", V.shape)


# ---------------------------------
# Step 3. Score 계산
# ---------------------------------

score = Q @ K.T

print("\n=== Score ===")
print(score)


# ---------------------------------
# Step 4. Scaling
# ---------------------------------

dk = Q.shape[-1]

scaled_score = score / (
    dk ** 0.5
)

print("\n=== Scaled Score ===")
print(scaled_score)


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
# Step 6. Weight 합 확인
# ---------------------------------

print("\n=== Weight Row Sum ===")
print(
    attention_weight.sum(dim=1)
)


# ---------------------------------
# Step 7. Attention Output 계산
# ---------------------------------

attention_output = (
    attention_weight @ V
)

print("\n=== Attention Output ===")
print(attention_output)

print(
    "Attention Output Shape :",
    attention_output.shape
)


# ---------------------------------
# Step 8. Q1 결과 확인
# ---------------------------------

print("\n=== Q1 ===")

print(
    "Q1 Attention Weight :",
    attention_weight[0]
)

print(
    "Q1 Attention Output :",
    attention_output[0]
)


# ---------------------------------
# Step 9. 모든 Query 결과 확인
# ---------------------------------

print("\n=== All Query Outputs ===")

for i in range(len(Q)):

    print(
        f"Q{i+1} Output :",
        attention_output[i]
    )