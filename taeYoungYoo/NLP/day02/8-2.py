from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

documents = [
    "인공지능은 다양한 산업에서 자동화와 의사결정을 지원합니다.",
    "머신러닝은 데이터를 이용하여 패턴을 학습하는 기술입니다.",
    "딥러닝은 인공신경망을 이용하여 복잡한 문제를 해결합니다.",
    "데이터 분석은 데이터를 통해 의미 있는 정보를 찾는 과정입니다.",
    "클라우드 컴퓨팅은 인터넷을 통해 컴퓨팅 자원을 제공합니다."
]

# 2. Document Vectorization
vectorizer = TfidfVectorizer()

document_vectors = vectorizer.fit_transform(documents)
print(document_vectors)

# 3. Query
query = input('검색 Query를 입력하세요:')

# 4. Query Vectorization
query_vector = vectorizer.transform([query])

# 5. Cosine Similarity
similarities = cosine_similarity(
    query_vector,
    document_vectors
    )

similarity_scores = similarities.flatten()


# 6. 모든 Score 확인
print("\n==== Similarity Scores ====")

for i, score in enumerate(similarity_scores):
    print(
        f"Document {i}: "
        f"{score:.4f}"
    )

# 7. Similarity 기준 정렬
sorted_indices = similarity_scores.argsort()[::-1]

# 8. 모든 검색 결과 출력
print("\n===== All Search Results =====")

for rank, idx in enumerate(
    sorted_indices,
    start=1
):

    print(f"\n[{rank}]")

    print(
        f"Document Index: {idx}"
    )

    print(
        f"Similarity: "
        f"{similarity_scores[idx]:.4f}"
    )

    print(
        f"Document: "
        f"{documents[idx]}"
    )

# 인프라
# ECS
# ECR
