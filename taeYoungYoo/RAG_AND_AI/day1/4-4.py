import faiss
import numpy as np

from sentence_transformers import SentenceTransformer

# Step 1. Embedding Model 준비
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# Step 2. Chunk 준비
chunks = [
    """제1조 출장 신청
직원은 출장을 진행하기 전에 부서장의 사전 승인을 받아야 한다.""",

    """제2조 출장비
출장 중 발생한 교통비와 식비는 회사 규정에 따라 실비로 정산한다.""",

    """제3조 숙박비
출장 시 숙박비는 1박당 최대 10만 원까지 지원한다.""",

    """제4조 정산 절차
출장을 마친 직원은 7일 이내에 영수증과 출장 보고서를 제출해야 한다.""",

    """제5조 해외 출장
해외 출장 시 항공권과 숙박비는 별도의 해외 출장 규정에 따른다."""
]


# Step 3. Metadata 준비
metadata = [
    {"source": "travel_policy.txt", "article": 1},
    {"source": "travel_policy.txt", "article": 2},
    {"source": "travel_policy.txt", "article": 3},
    {"source": "travel_policy.txt", "article": 4},
    {"source": "travel_policy.txt", "article": 5}
]


# Step 4. Embedding 생성
embeddings = model.encode(chunks)

embeddings = np.asarray(
    embeddings,
    dtype=np.float32
)

print("Embedding Shape:", embeddings.shape)


# Step 5. FAISS Index 생성
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

print(index)

print(index.d) # 384
print(index.ntotal) # 5


# Step 6. Chunk와  Index 매핑 확인
print("Chunk와 Index 매핑")

for i, chunk in enumerate(chunks):
    print(f"\nIndex: {i}")
    print('Chunk:', chunk)


# Step 7. 저장된 Vector 확인
stored_vector = index.reconstruct(2)
print("\nStored Vector Shape:", stored_vector.shape)
print(
    "Vector 일치:", 
    np.allclose(embeddings[2], stored_vector)
    )
# 5. 모든 벡터 확인
vectors = index.reconstruct_n(0, index.ntotal)

print("All Vectors Shape:", vectors.shape)
print("All Vectors:", vectors)



# Step 8. 사용자 질문
query = "출장할 때 숙박비는 얼마까지 지원되나요?"

query_embedding = model.encode([query])

query_embedding = np.asarray(
    query_embedding,
    dtype=np.float32
)

# Step 9. FAISS 검색
k = 3
D, I = index.search(query_embedding, k)
print(query)
print("D", D) # [[0.6832887  0.9411449  0.95142215]]
print("I", I) # [[2 0 4]]



# Step 10. 검색 결과와 Chunk 연결
for rank, (idx, distance) in enumerate(zip(I[0], D[0]), start=1):
    idx = int(idx)

    print(f"\nRank {rank}")
    print("Index:", idx)
    print('Distance:', float(distance))
    print("Chunk:", chunks[idx])
    print('Metadata:', metadata[idx])


# Step 11. 여러 질문 비교
questions = [
            '출장 숙박비는 얼마인가요?',
            "출장을 가려면 누구의 승인이 필요한가요?",
            "출장 후 언제까지 영수증을 제출해야 하나요?"
            ]


for question in questions:
    query_vector = model.encode([question])

    query_vector = np.asarray(
        query_vector,
        dtype=np.float32
    )

    D, I = index.search(query_vector, k=1)

    idx = int(I[0][0])

    print("\nQuestion:", question)
    print("Retrieved Index:", idx)
    print("Retrieved Chunk:", chunks[idx])


assert index.ntotal == len(chunks)
assert len(chunks) == len(metadata)
assert index.d == embeddings.shape[1]

print("\nMini 실습 ④ 완료!")
