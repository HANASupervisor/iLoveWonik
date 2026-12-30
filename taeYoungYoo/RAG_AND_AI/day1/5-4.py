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
# 5. Query 준비
# ==========================================

query = "RAG가 무엇인가요?"

query_vector = model.encode(
    [query],
    convert_to_numpy=True
).astype("float32")

faiss.normalize_L2(query_vector)

print("\n사용자 질문:", query)
print("Query Vector Shape:", query_vector.shape)

# ==========================================
# 6. K 값별 검색
# ==========================================

k_values = [1, 2, 3]

comparison_results = []

for k in k_values:

    distances, indices = index.search(
        query_vector,
        k
    )

    print("\n" + "=" * 60)
    print(f"Top-{k} 검색 결과")
    print("=" * 60)

    for rank, (idx, score) in enumerate(
        zip(indices[0], distances[0]),
        start=1
    ):
        if idx < 0:
            continue

        document_text = documents[int(idx)]

        print(f"\n[Top-{rank}]")
        print(f"문서 인덱스: {idx}")
        print(f"유사도: {score:.4f}")
        print(f"원본 Text: {document_text}")

        comparison_results.append({
            "k": k,
            "rank": rank,
            "document_id": int(idx),
            "score": float(score),
            "text": document_text
        })

# ==========================================
# 7. K 값별 검색 문서 수 비교
# ==========================================

print("\n" + "=" * 60)
print("K 값별 검색 결과 비교")
print("=" * 60)

for k in k_values:

    results = [
        result
        for result in comparison_results
        if result["k"] == k
    ]

    print(f"\nK = {k}")
    print(f"검색된 문서 수: {len(results)}")

    for result in results:
        print(
            f"{result['rank']}위 | "
            f"유사도: {result['score']:.4f} | "
            f"{result['text']}"
        )

print("\nMini 실습 ④ 완료!")