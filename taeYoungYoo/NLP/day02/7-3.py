# Mini 실습 ③ — Query와 Documents 비교

import numpy as np


# ============================================================
# 1. Query / Documents
# ============================================================

query = "인공지능의 장점은 무엇인가요?"

documents = [
    "인공지능은 다양한 산업에서 생산성을 크게 향상시킵니다.",
    "블록체인은 데이터를 안전하게 저장하는 기술입니다.",
    "머신러닝은 데이터로부터 패턴을 학습하는 방법입니다.",
    "기후 변화는 전 세계 경제에 큰 영향을 미치고 있습니다."
]


# ============================================================
# 2. Vector 준비
#    실제 Embedding Model의 결과라고 가정
# ============================================================

query_vec = np.array([
    0.1, 0.2, 0.7
])

doc_vecs = np.array([
    [0.2, 0.1, 0.6],   # Document 1
    [0.8, 0.1, 0.1],   # Document 2
    [0.1, 0.2, 0.7],   # Document 3
    [0.3, 0.3, 0.4]    # Document 4
])


# ============================================================
# 3. Shape 확인
# ============================================================

print("Query Shape:", query_vec.shape)
print("Documents Shape:", doc_vecs.shape)


# ============================================================
# 4. Cosine Similarity 함수
# ============================================================

def cosine_similarity(a, b):

    dot_product = np.dot(a, b)

    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)

    return dot_product / (norm_a * norm_b)


# ============================================================
# 5. Query와 모든 Document 비교
# ============================================================

scores = []

for doc in doc_vecs:

    score = cosine_similarity(
        query_vec,
        doc
    )

    scores.append(score)


# ============================================================
# 6. 모든 Similarity 출력
# ============================================================

print("\n[Similarity Results]")

for i, score in enumerate(scores, start=1):

    print(
        f"Document {i}: "
        f"{score:.4f}"
    )


# ============================================================
# 7. 가장 유사한 Document 찾기
# ============================================================

best_index = np.argmax(scores)


# ============================================================
# 8. 검색 결과 출력
# ============================================================

print("\n[Top-1 Document]")

print(
    "Document:",
    best_index + 1
)

print(
    "Text:",
    documents[best_index]
)

print(
    f"Similarity: "
    f"{scores[best_index]:.4f}"
)