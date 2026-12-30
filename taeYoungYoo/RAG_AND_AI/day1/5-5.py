import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

# ==========================================
# 1. 실습 문서 준비
# ==========================================

documents = [
    "RAG는 외부 문서를 검색하여 LLM의 답변 생성에 활용하는 기술입니다.",
    "Embedding은 텍스트를 숫자 벡터로 변환하는 기술입니다.",
    "FAISS는 벡터 간 유사도를 기반으로 검색하는 라이브러리입니다.",
    "Vector Database는 임베딩 벡터를 저장하고 검색하는 시스템입니다.",
    "RAG는 Retrieval과 Generation의 두 단계로 구성됩니다.",
    "LLM은 입력된 문맥을 기반으로 새로운 텍스트를 생성합니다."
]

# ==========================================
# 2. Embedding Model 준비
# ==========================================

model = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)

# ==========================================
# 3. Document Embedding
# ==========================================

document_vectors = model.encode(
    documents,
    convert_to_numpy=True
).astype("float32")

faiss.normalize_L2(document_vectors)

# ==========================================
# 4. FAISS Index 생성
# ==========================================

dimension = document_vectors.shape[1]

index = faiss.IndexFlatIP(dimension)
index.add(document_vectors)

print("저장된 문서 수:", index.ntotal)

# ==========================================
# 5. Retrieval 함수 정의
# ==========================================

def retrieve(query, k=3):

    # Query Embedding
    query_vector = model.encode(
        [query],
        convert_to_numpy=True
    ).astype("float32")

    faiss.normalize_L2(query_vector)

    # K 값 검증
    if k < 1:
        raise ValueError("k는 1 이상이어야 합니다.")

    if index.ntotal == 0:
        return []

    k = min(k, index.ntotal)

    # Vector Search
    distances, indices = index.search(
        query_vector,
        k
    )

    # 검색 결과 정리
    results = []

    for rank, (idx, score) in enumerate(
        zip(indices[0], distances[0]),
        start=1
    ):
        if idx < 0:
            continue

        results.append({
            "rank": rank,
            "text": documents[int(idx)],
            "score": float(score)
        })

    return results


# ==========================================
# 6. 첫 Retrieval 함수 실행
# ==========================================

query = "RAG가 무엇인가요?"

results = retrieve(query, k=3)

print("\n=== Retrieval 결과 ===")

for result in results:
    print(f"\n[Top-{result['rank']}]")
    print("원본 Text:", result["text"])
    print("유사도:", round(result["score"], 4))


# ==========================================
# 7. 여러 Query 실행
# ==========================================

queries = [
    "RAG가 무엇인가요?",
    "Embedding이란 무엇인가요?",
    "Vector Database란 무엇인가요?"
]

print("\n=== 여러 Query 검색 ===")

for query in queries:

    results = retrieve(query, k=2)

    print("\n질문:", query)

    for result in results:
        print(
            f"{result['rank']}위 | "
            f"{result['text']}"
        )


# ==========================================
# 8. K 값 변경 실험
# ==========================================

print("\n=== Top-K 비교 ===")

for k in [1, 2, 3]:

    results = retrieve(
        "RAG가 무엇인가요?",
        k=k
    )

    print(f"\nK = {k}")

    for result in results:
        print(
            f"{result['rank']}위 | "
            f"유사도: {result['score']:.4f} | "
            f"{result['text']}"
        )

print("\nMini 실습 ⑤ 완료!")