import numpy as np
import pandas as pd

# Token 준비

sentence = '그녀는 오늘 학교에 갔다'
tokens = sentence.split()

print(tokens)

# 2. 가상의 Token Vector
vectors = {
    "그녀는": np.array([0.8, 0.1]),
    "오늘": np.array([0.2, 0.7]),
    "학교에": np.array([-0.5, 0.6]),
    "갔다": np.array([-0.3, -0.4])
}

# 3. Cosine Similarity
def consine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# 모든 Token 관계 계산
similarity_matrix = []

for token1 in tokens:
    row = []
    for token2 in tokens:
        score = consine_similarity(
            vectors[token1],
            vectors[token2]
        )

        row.append(score)
    similarity_matrix.append(row)

similarity_matrix = np.arrary(similarity_matrix)

# 5. Matrix  출력
df = pd.DataFrame(similarity_matrix,
                  index=tokens,
                  columns=tokens)

print("\n[Token Similarity Matrix]")
print(df.round(2))

# 6. 가장 관련 높은 Token 찾기
print('\n[Most Related Token]')

for i, token in enumerate(tokens):
    scores = similarity_matrix[i].copy()

    # 자기 자신 제외
    scores[i] = -np.inf

    best_index = np.argmax(scores)

    print(
        f"{token} -> {tokens[best_index]}"
        f"({scores[best_index]:.2f})"
    )