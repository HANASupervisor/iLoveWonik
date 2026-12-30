import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

# 1. 실습 문서 준비
documents = [
    "RAG는 외부 문서를 검색하여 LLM의 답변 생성에 활용하는 기술입니다.",
    "Embedding은 텍스트를 숫자 벡터로 변환하는 기술입니다.",
    "FAISS는 벡터 간 유사도를 기반으로 검색하는 라이브러리입니다.",
    "Vector Database는 임베딩 벡터를 저장하고 검색하는 시스템입니다.",
    "RAG는 Retrieval과 Generation의 두 단계로 구성됩니다.",
    "LLM은 입력된 문맥을 기반으로 새로운 텍스트를 생성합니다."
]

# 2. Embedding Model 준비
model = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)

# 3. Document Embedding
document_vectors = model.encode(documents)

faiss.normalize_L2(document_vectors)

# faissDB 생성
dimension = document_vectors.shape[1]
print(dimension)

index = faiss.IndexFlatL2(dimension)

# faissDB에 데이터 집어넣기
index.add(document_vectors)


# 5. 여러 Query 준비
queries = [
    "RAG가 무엇인가요?",
    "RAG의 장점은 무엇인가요?",
    "벡터 데이터베이스란 무엇인가요?"
]

# 6. Query별 Retrieval 실행
k = 3
comparison_results = []


for query in queries:
    # 쿼리 벡터
    query_vector = model.encode(
        [query],
        convert_to_numpy=True
        ).astype("float32")
    # 쿼리 벡터 정규화
    faiss.normalize_L2(query_vector)

    # 쿼리 벡터 검색
    distances, indices = index.search(
        query_vector,
        k
    )
    print("=" * 20)
    print('Query:', query)
    print('=' * 20)

    # 검색 결과 출력
    for rank, (idx, score) in enumerate(zip(indices[0], distances[0]), start=1):
        if idx < 0:
            continue

        document_text = documents[int(idx)] 

        print(f"[Top-{rank}]")
        print(f"문서 인덱스: {idx}")
        print(f"유사도: {score:.4f}")
        print(f"원본 Text: {document_text}")

        comparison_results.append({
            "query": query,
            "rank": rank,
            "document_id": int(idx),
            "score": float(score),
            'text': document_text
        })


# Query별 Top-1 결과 비교
print("=" * 20)
print("Query별 Top-1 검색 결과 비교")
print('=' * 20)


for result in comparison_results:
    if result['rank'] == 1:
        print(f"질문: {result['query']}")
        print(f"Top-1 문서: {result['text']}")
        print(f"유사도: {result['score']:.4f}")


print("Mini 실습 완료")











