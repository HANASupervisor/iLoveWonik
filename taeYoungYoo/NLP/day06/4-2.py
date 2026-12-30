# Mini 실습 ② — Score 직접 계산

import torch

# ---------------------------------
# Step 1. Q, K Tensor 준비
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
# Step 2. Shape 확인
# ---------------------------------

print("Q Shape :", Q.shape)
print("K Shape :", K.shape)


# ---------------------------------
# Step 3. K Transpose
# ---------------------------------

print("K.T Shape :", K.T.shape)


# ---------------------------------
# Step 4. Attention Score 계산
# ---------------------------------

score = Q @ K.T

print("\nScore (QK^T)")
print(score)

print("\nScore Shape :", score.shape)


# ---------------------------------
# Step 5. Q1 × K1 직접 계산
# ---------------------------------

q1_k1 = torch.dot(Q[0], K[0])

print("\nQ1 · K1")
print(q1_k1)


# ---------------------------------
# Step 6. Q1과 모든 Key 비교
# ---------------------------------

print("\nQ1 vs All Keys")

for i in range(len(K)):
    value = torch.dot(Q[0], K[i])

    print(
        f"Q1 · K{i+1} = "
        f"{value.item():.4f}"
    )


# ---------------------------------
# Step 7. 각 Query의 최대 Score Key
# ---------------------------------

print("\nHighest Score Key")

for i in range(len(Q)):

    key_index = torch.argmax(score[i]).item()
    max_score = score[i, key_index].item()

    print(
        f"Q{i+1} → K{key_index+1} "
        f"(Score = {max_score:.4f})"
    )