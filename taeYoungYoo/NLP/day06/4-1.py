# 29. Mini 실습 ① — Q/K/V Tensor 확인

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
# Step 2. Tensor 확인
# ---------------------------------

print("=== Q ===")
print(Q)

print("\n=== K ===")
print(K)

print("\n=== V ===")
print(V)


# ---------------------------------
# Step 3. Shape 확인
# ---------------------------------

print("\n=== Tensor Shape ===")

print("Q Shape :", Q.shape)
print("K Shape :", K.shape)
print("V Shape :", V.shape)


# ---------------------------------
# Step 4. Token 수 / Dimension 확인
# ---------------------------------

print("\n=== Dimension ===")

print("Token 수 :", Q.shape[0])
print("dk :", Q.shape[-1])
print("dv :", V.shape[-1])


# ---------------------------------
# Step 5. Token1의 Q/K/V 확인
# ---------------------------------

print("\n=== Token 1 ===")

print("Q1 :", Q[0])
print("K1 :", K[0])
print("V1 :", V[0])


# ---------------------------------
# Step 6. Q/K Dimension 비교
# ---------------------------------

print("\n=== Q/K Dimension ===")

print(
    "Q Dimension :",
    Q.shape[-1]
)

print(
    "K Dimension :",
    K.shape[-1]
)


# ---------------------------------
# Step 7. K Transpose Shape 확인
# ---------------------------------

print("\n=== K Transpose ===")

print("K Shape   :", K.shape)
print("K.T Shape :", K.T.shape)


# ---------------------------------
# 다음 실습에서 실행
# ---------------------------------

# score = Q @ K.T