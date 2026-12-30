from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# 1. Documents
documents = [
    "인공지능은 다양한 산업에서 자동화와 의사결정을 지원합니다.",
    "머신러닝은 데이터를 이용하여 패턴을 학습하는 기술입니다.",
    "딥러닝은 인공신경망을 이용하여 복잡한 문제를 해결합니다.",
    "데이터 분석은 데이터를 통해 의미 있는 정보를 찾는 과정입니다.",
    "클라우드 컴퓨팅은 인터넷을 통해 컴퓨팅 자원을 제공합니다."
]

# 2. Preprocessing
def preprocess(text):
    text = text.lower()
    text = text.strip()
    return text

processed_documents = [
    preprocess(doc)
    for doc in documents
]

# 3. Document Vectorization
vectorizer = TfidfVectorizer()

document_vectors = vectorizer.fit_transform(
    processed_documents
)

print(
    "Document Matrix:",
    document_vectors.shape
)

# ==========================================
# 4. Query
# ==========================================

query = input(
    "\n검색 Query를 입력하세요: "
)

processed_query = preprocess(query)


# ==========================================
# 5. Query Vectorization
# ==========================================

query_vector = vectorizer.transform(
    [processed_query]
)

print(
    "Query Vector:",
    query_vector.shape
)


# ==========================================
# 6. Cosine Similarity
# ==========================================

similarities = cosine_similarity(
    query_vector,
    document_vectors
)

similarity_scores = similarities.flatten()


# ==========================================
# 7. Top K Documents
# ==========================================

top_k = 3

top_indices = np.argsort(
    similarity_scores
)[::-1][:top_k]


# ==========================================
# 8. Search Result
# ==========================================

print("\n===== Search Results =====")

for rank, idx in enumerate(
    top_indices,
    start=1
):

    print(f"\n[{rank}]")

    print(
        f"Similarity: "
        f"{similarity_scores[idx]:.4f}"
    )

    print(
        f"Document: "
        f"{documents[idx]}"
    )