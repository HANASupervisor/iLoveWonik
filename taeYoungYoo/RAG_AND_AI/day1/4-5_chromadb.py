import numpy as np
import chromadb
from sentence_transformers import SentenceTransformer

# Step 1. Embedding Model 준비
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
print("Embedding Model 준비 완료")


# Step 2. Document 준비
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


# Step 3. Chunking
chunks = [chunk.strip() for chunk in document.strip().split('\n\n') if chunk.strip()]
print(chunks)

# print(chunks)
print("\nChunk Count:", len(chunks))
for i, chunk in enumerate(chunks):
    print(f"\nChunk {i + 1}")
    print(chunk)


# Step 4. Metadata 준비
metadata = [
    {'source': 'travel_policy.txt', 'article': i + 1}
    for i in range(len(chunks))
]
ids = [f"travel_policy_article_{i + 1}" for i in range(len(chunks))]
print(metadata)
print(ids)


# Step 5. Embedding 생성
embeddings = model.encode(chunks)
embeddings = np.asarray(embeddings, dtype=np.float32)
print(embeddings.shape)


# Step 6. ChromaDB Collection 생성
client = chromadb.PersistentClient(path='./chroma_travel_db')

# 데이터 베이스 안에 콜랙션 생성 근데 
collection = client.get_or_create_collection(
    name='travel_policy',
    metadata={"hnsw:space": "l2"},
)

print(collection.name)
print(embeddings.shape[1])
print(collection.count())


# Step 7. Vector + Document + Metadata 저장
collection.upsert(
    ids=ids,
    embeddings=embeddings.tolist(),
    documents=chunks,
    metadatas=metadata,
)
print("\nVector 저장 완료")
print("Stored Vector Count:", collection.count())


# Step 8. 저장 결과 검증
stored = collection.get(ids=ids, include=["documents", "metadatas"])
assert len(stored["ids"]) == len(chunks)
assert len(chunks) == len(metadata)
assert all(doc in chunks for doc in stored["documents"])
print("Vector Store 검증 완료")


# Step 9. 사용자 질문
query = "출장할 때 숙박비는 얼마까지 지원되나요?"
print("query", query)

# Step 10. Query Embedding
query_embedding = np.asarray(model.encode([query]), dtype=np.float32)
print("query_embedding:", query_embedding.shape)

# Step 11. ChromaDB Similarity Search
k = 3
results = collection.query(
    query_embeddings= query_embedding.tolist(),
    n_results=min(k, collection.count()),
    include=["documents", "metadatas", 'distances'],
)

# Step 12. 검색 결과 출력
print("\nTop-K Search Results")
for rank, (doc_id, distance, chunk, meta) in enumerate(
    zip(
        results['ids'][0],
        results['distances'][0],
        results["documents"][0],
        results['metadatas'][0]
    ), start=1
):
    print(f"\nRank {rank}")
    print("ID:", doc_id)
    print("Distance:", float(distance))
    print("Chunk:", chunk)
    print("Metadata:", meta)


# Step 13. 최종 결과
print("\n===== Pipeline Summary =====")
print("Chunk Count:", len(chunks))
print("Embedding Shape:", embeddings.shape)
print("Stored Vector Count:", collection.count())
print("Query Shape:", query_embedding.shape)
print("Retrieved Chunk Count:", len(results['ids'][0]))
print("\nMini 실습 ⑤ 완료! (ChromaDB)")