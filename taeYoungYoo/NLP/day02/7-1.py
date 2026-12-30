# ============================================================
# Mini 실습 ① — 두 Vector의 방향 비교
#
# 목표:
# 1. 두 Vector를 생성한다.
# 2. Vector를 2차원 좌표에 표시한다.
# 3. 두 Vector의 방향을 비교한다.
# 4. 내적과 Vector 크기를 계산한다.
# 5. Cosine Similarity를 직접 계산한다.
# 6. Vector 방향과 Similarity의 관계를 확인한다.
# ============================================================

import numpy as np
import matplotlib.pyplot as plt


# ============================================================
# 1. 두 Vector 생성
# ============================================================

A = np.array([1, 2])
B = np.array([2, 1])

print("========================================")
print("1. Vector 확인")
print("========================================")

print("Vector A:", A)
print("Vector B:", B)

print("A Shape:", A.shape)
print("B Shape:", B.shape)


# ============================================================
# 2. Vector를 2차원 좌표에 표시
# ============================================================

plt.figure(figsize=(6, 6))

# Vector A
plt.quiver(
    0, 0,
    A[0], A[1],
    angles="xy",
    scale_units="xy",
    scale=1,
    label="Vector A"
)

# Vector B
plt.quiver(
    0, 0,
    B[0], B[1],
    angles="xy",
    scale_units="xy",
    scale=1,
    label="Vector B"
)

# Vector 끝점 표시
plt.text(
    A[0] + 0.05,
    A[1] + 0.05,
    "A(1, 2)"
)

plt.text(
    B[0] + 0.05,
    B[1] + 0.05,
    "B(2, 1)"
)

# 그래프 범위
plt.xlim(0, 3)
plt.ylim(0, 3)

plt.xlabel("X")
plt.ylabel("Y")

plt.title("Vector A vs Vector B")

plt.grid()
plt.legend()

plt.show()


# ============================================================
# 3. 두 Vector의 내적(Dot Product) 계산
# ============================================================

dot_product = np.dot(A, B)

print()
print("========================================")
print("2. Dot Product")
print("========================================")

print("A · B =", dot_product)

# 직접 계산하면
#
# A · B
# = (1 × 2) + (2 × 1)
# = 2 + 2
# = 4


# ============================================================
# 4. 각 Vector의 크기(Norm) 계산
# ============================================================

norm_A = np.linalg.norm(A)
norm_B = np.linalg.norm(B)

print()
print("========================================")
print("3. Vector Norm")
print("========================================")

print("||A|| =", norm_A)
print("||B|| =", norm_B)

# A
# √(1² + 2²)
# = √5
#
# B
# √(2² + 1²)
# = √5


# ============================================================
# 5. Cosine Similarity 계산
# ============================================================

cosine_similarity = dot_product / (norm_A * norm_B)

print()
print("========================================")
print("4. Cosine Similarity")
print("========================================")

print("Cosine Similarity:", cosine_similarity)

# 보기 좋게 소수점 4자리까지 출력
print(
    f"Cosine Similarity: "
    f"{cosine_similarity:.4f}"
)


# ============================================================
# 6. 결과 해석
# ============================================================

print()
print("========================================")
print("5. 결과 해석")
print("========================================")

print("Vector A:", A)
print("Vector B:", B)

print(
    f"Cosine Similarity = "
    f"{cosine_similarity:.4f}"
)

print()
print(
    "두 Vector의 방향이 완전히 같지는 않지만 "
    "비교적 비슷한 방향을 향하고 있습니다."
)