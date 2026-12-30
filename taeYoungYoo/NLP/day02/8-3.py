from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# 1. Documents
documents = [
    "AI 기술 데이터",
    "Cloud 기술 서버",
    "NLP 기술 데이터"
]

# 2. Document Vectorization
vectorizer = TfidfVectorizer()

x = vectorizer.fit_transform(documents)

# ==========================================
# 3. Search Function
# ==========================================

def search(query):

    # Query Vectorization
    query_vector = vectorizer.transform(
        [query]
    )

    # Cosine Similarity
    similarities = cosine_similarity(
        query_vector,
        x
    )

    scores = similarities[0]

    # Best Document
    best_index = scores.argmax()

    # 모든 Score 출력
    print("\n==========================")
    print("Query:", query)
    print("==========================")

    for i, score in enumerate(scores):

        print(
            f"D{i + 1}: "
            f"{score:.4f} | "
            f"{documents[i]}"
        )

    # 최종 검색 결과
    print("\nBest Document:")
    print(documents[best_index])

    print(
        "Best Score:",
        f"{scores[best_index]:.4f}"
    )


# ==========================================
# 4. Query A
# ==========================================

search(
    "AI 데이터"
)


# ==========================================
# 5. Query B
# ==========================================

search(
    "Cloud 서버"
)


# ==========================================
# 6. Query C
# ==========================================

search(
    "NLP 데이터"
)