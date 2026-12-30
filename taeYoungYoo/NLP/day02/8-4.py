# Mini 실습 ④ — 나만의 Documents로 검색하기

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ==========================================
# 1. 나만의 Documents
# ==========================================

documents = [
    "Python 데이터 분석",
    "Java 웹 개발",
    "AI 딥러닝 모델",
    "Cloud 서버 운영",
    "NLP 자연어 처리"
]


# ==========================================
# 2. Document Vectorization
# ==========================================

vectorizer = TfidfVectorizer()

document_vectors = vectorizer.fit_transform(
    documents
)


# ==========================================
# 3. Vocabulary 확인
# ==========================================

print("Vocabulary:")
print(
    vectorizer.get_feature_names_out()
)


# ==========================================
# 4. Search Function
# ==========================================

def search(query):

    # Query Vectorization
    query_vector = vectorizer.transform(
        [query]
    )

    # Cosine Similarity
    similarities = cosine_similarity(
        query_vector,
        document_vectors
    )

    scores = similarities[0]

    # Best Index
    best_index = scores.argmax()

    # 모든 검색 결과
    print("\n==========================")
    print("Query:", query)
    print("==========================")

    for i, score in enumerate(scores):

        print(
            f"D{i + 1}: "
            f"{score:.4f} | "
            f"{documents[i]}"
        )

    # Best Result
    print("\n===== Best Result =====")

    print(
        "Document:",
        documents[best_index]
    )

    print(
        "Similarity:",
        f"{scores[best_index]:.4f}"
    )


# ==========================================
# 5. 사용자 Query
# ==========================================

query = input(
    "\n검색할 내용을 입력하세요: "
)


# ==========================================
# 6. Search
# ==========================================

search(query)