# Mini 실습 ⑤ — Query를 바꿔보자

import torch

# ---------------------------------
# Step 1. Q, K, V 준비
# ---------------------------------

Q = torch.tensor([
    [ 0.12, -0.03,  0.25],
    [ 0.80, -0.40,  0.10],
    [-0.20,  0.70,  0.30],
    [ 0.40,  0.10, -0.60]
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
# Step 3. Score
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

weight = torch.softmax(
    scaled_score,
    dim=1
)

print("\n=== Attention Weight ===")
print(weight)


# ---------------------------------
# Step 6. Weight 합 확인
# ---------------------------------

print("\n=== Row Sum ===")
print(weight.sum(dim=1))


# ---------------------------------
# Step 7. Attention Output
# ---------------------------------

output = weight @ V

print("\n=== Attention Output ===")
print(output)


# ---------------------------------
# Step 8. Query별 비교
# ---------------------------------

print("\n=== Query Comparison ===")

for i in range(len(Q)):

    key_index = torch.argmax(
        weight[i]
    ).item()

    max_weight = weight[
        i, key_index
    ].item()

    print(f"\nQ{i+1}")

    print(
        "Score  :",
        score[i]
    )

    print(
        "Weight :",
        weight[i]
    )

    print(
        f"Highest Weight → "
        f"K{key_index+1} "
        f"({max_weight:.4f})"
    )

    print(
        "Output :",
        output[i]
    )