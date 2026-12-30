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

print(document_vectors)

# 각 문서의 임베딩 벡터를 길이가 1인 벡터로 정규화
faiss.normalize_L2(document_vectors)
print(document_vectors)


# 4. FAISS Index 생성
dimension = document_vectors.shape[1] # 임베딩 벡터의 길이 384

# FAISS 인덱스를 만들 때는 벡터의 차원을 알려줘야 함.
index = faiss.IndexFlatIP(dimension)

# FAISS DB에 저장하기
index.add(document_vectors)

print("저장된 문서 수:", index.ntotal)

# 5. Query 입력
query = "RAG가 무엇인가요?"
print('사용자 질문:', query)


# 6. Query Embedding
query_vector = model.encode(
    [query],
    convert_to_numpy=True
).astype('float32')

# query_vector도 정규화해주기 이제 유사도 계산해서 RAG 찾아야지
faiss.normalize_L2(query_vector)
print(query_vector.shape)

# 7. Vector Search
k = 3

# faissDB에서 검색해서 거리 계산해서 유사한 컨텍스트 추출해야함
distances, indices = index.search(
    query_vector,
    k
)

print("\n검색 점수:", distances) # [[0.45291454 0.40038174 0.18002959]]
print('검색 인덱스:', indices) # [[0 4 5]]

# 8. Original Text 출력
print("==== Retrieval ====")

for rank, (idx, score) in enumerate(zip(indices[0], distances[0]), start=1):
    if idx < 0:
        continue

    print(f"\n[Top-{rank}]")
    print(f"문서 인덱스: {idx}")
    print(f"유사도: {score:.4f}")
    print(f"원본 Text: {documents[int(idx)]}")

print('Retrieval 실습 완료!!')