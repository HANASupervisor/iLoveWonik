import faiss
import numpy as np

from sentence_transformers import SentenceTransformer


# =========================================
# Step 1. Embedding Model 준비
# =========================================

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

print("Embedding Model 준비 완료")


# =========================================
# Step 2. Document 준비
# =========================================

document = """
제1조 출장 신청
직원은 출장을 진행하기 전에 부서장의 사전 승인을 받아야 한다.

제2조 출장비
출장 중 발생한 교통비와 식비는 회사 규정에 따라 실비로 정산한다.

제3조 숙박비
출장 시 숙박비는 1박당 최대 10만 원까지 지원한다.

제4조 정산 절차
출장을 마친 직원은 7일 이내에 영수증과 출장 보고서를 제출해야 한다.

제5조 해외 출장
해외 출장 시 항공권과 숙박비는 별도의 해외 출장 규정에 따른다.
"""

print("\nDocument 준비 완료")


# =========================================
# Step 3. Chunking
# =========================================

chunks = [
    chunk.strip()
    for chunk in document.strip().split("\n\n")
    if chunk.strip()
]

print("\nChunk Count:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i+1}")
    print(chunk)


# =========================================
# Step 4. Metadata 준비
# =========================================

metadata = [
    {
        "source": "travel_policy.txt",
        "article": i + 1
    }
    for i in range(len(chunks))
]


# =========================================
# Step 5. Embedding 생성
# =========================================

embeddings = model.encode(chunks)

embeddings = np.asarray(
    embeddings,
    dtype=np.float32
)

print("\nEmbedding Shape:", embeddings.shape)


# =========================================
# Step 6. FAISS Index 생성
# =========================================

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

print("\nIndex Dimension:", index.d)
print("Initial Vector Count:", index.ntotal)


# =========================================
# Step 7. Vector 저장
# =========================================

index.add(embeddings)

print("\nVector 저장 완료")
print("Stored Vector Count:", index.ntotal)


# =========================================
# Step 8. 저장 결과 검증
# =========================================

assert index.ntotal == len(chunks)
assert len(chunks) == len(metadata)

print("Vector Store 검증 완료")


# =========================================
# Step 9. 사용자 질문
# =========================================

query = "출장할 때 숙박비는 얼마까지 지원되나요?"

print("\nQuestion:", query)


# =========================================
# Step 10. Query Embedding
# =========================================

query_embedding = model.encode([query])

query_embedding = np.asarray(
    query_embedding,
    dtype=np.float32
)

print("Query Shape:", query_embedding.shape)


# =========================================
# Step 11. FAISS Similarity Search
# =========================================

k = 3

D, I = index.search(
    query_embedding,
    k
)


# =========================================
# Step 12. 검색 결과 출력
# =========================================

print("\nTop-K Search Results")

for rank, (idx, distance) in enumerate(
    zip(I[0], D[0]),
    start=1
):
    idx = int(idx)

    print(f"\nRank {rank}")
    print("Index:", idx)
    print("Distance:", float(distance))
    print("Chunk:", chunks[idx])
    print("Metadata:", metadata[idx])


# =========================================
# Step 13. 최종 결과
# =========================================

print("\n========== Pipeline Summary ==========")

print("Document Count:", 1)
print("Chunk Count:", len(chunks))
print("Embedding Shape:", embeddings.shape)
print("Stored Vector Count:", index.ntotal)
print("Query Shape:", query_embedding.shape)
print("Retrieved Chunk Count:", len(I[0]))

print("\nMini 실습 ⑤ 완료!")