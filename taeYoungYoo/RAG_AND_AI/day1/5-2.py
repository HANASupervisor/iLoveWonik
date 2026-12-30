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
document_vectors = model.encode(
    documents,
    convert_to_numpy=True
).astype('float32')

# Document Embedding한거 정규화 하기
faiss.normalize_L2(document_vectors)

print(document_vectors.shape)

# 4. faissDB 만들기
dimension = document_vectors.shape[1]
print(dimension)

# db에 저장하려면 벡터의 길이를 어떻게 할지를 넣어줘야한다.
index = faiss.IndexFlatIP(dimension)

# faissDB에 벡터 할당하기
index.add(document_vectors)

# 5. Query 입력
query = "RAG가 무엇인가요?"
print("사용자 질문: ", query)

# 6. Query Embedding
query_vector = model.encode(
    [query],
    convert_to_numpy=True
).astype("float32")

faiss.normalize_L2(query_vector)
print(query_vector.shape)


# 7. 전체 문서 검색
k = index.ntotal

distances, indices = index.search(
    query_vector,
    k
)

print('검색 점수:')
print(distances)

print('검색 인덱스:')
print(indices)


# 8. 전체 검색 결과 출력
print('==== 전체 Retrieval 결과 ====')

for rank, (idx, score) in enumerate(zip(indices[0], distances[0]), start=1):
    if idx < 0:
        continue

    print(f"검색 순위:", {rank})
    print(f"문서 인덱스: {idx}")
    print(f"유사도: {score:.4f}")
    print(f"원본 Text: {documents[int(idx)]}")


# 9. Top-3와 전체 검색 비교
k = 3
print("=== Top-3 검색 결과 ===")
top3_distances, top3_indices = index.search(
    query_vector,
    k
)

for rank, (idx, score) in enumerate(
    zip(top3_indices[0], top3_distances[0]),
    start=1
):
    if idx < 0:
        continue

    print(
        f"{rank}위 | "
        f"유사도: {score:.4f}"
        f"{documents[int(idx)]}"
    )

print("\nMini 실습 ② 완료!")
