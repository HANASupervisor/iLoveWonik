import faiss
import numpy as np

from sentence_transformers import SentenceTransformer

# Step 1. Embedding Model 준비
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

dimension = model.get_sentence_embedding_dimension()
print("Embedding Dimension:", dimension)

# Step 2. 출장 규정 문서 준비
document = """
제1조 출장 신청
직원은 출장을 진행하기 전에 부서장의 사전 승인을 받아야 한다.

제2조 출장비
출장 중 발생한 교통비와 식비는 회사 규정에 따라 실비로 정산한다.

제3조 숙박비
출장 시 숙박비는 1박당 최대 10만 원까지 지원한다.

제4조 정산 절차
출장을 마친 직원은 7일 이내에 영수증과 출장 보고서를 제출해야 한다.
"""

# Step 3. Chunk 분할
chunks = [
    chunk.strip()
    for chunk in document.strip().split("\n\n")
    if chunk.strip()
]

print(chunks)

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i + 1}")
    print(chunk)

'''
Chunk 1
제1조 출장 신청
직원은 출장을 진행하기 전에 부서장의 사전 승인을 받아야 한다.

Chunk 2
제2조 출장비
출장 중 발생한 교통비와 식비는 회사 규정에 따라 실비로 정산한다.

Chunk 3
제3조 숙박비
출장 시 숙박비는 1박당 최대 10만 원까지 지원한다.

Chunk 4
제4조 정산 절차
출장을 마친 직원은 7일 이내에 영수증과 출장 보고서를 제출해야 한다.
'''

# Step 4. Chunk Embedding
embeddings = model.encode(chunks)
embeddings = np.asarray(
    embeddings,
    dtype=np.float32
)

print("Embedding Shape:", embeddings.shape)


# Step 5. FAISS Index 생성
index = faiss.IndexFlatL2(dimension)

print("\nIndex Dimension:", index.d)
print("초기 저장 개수:", index.ntotal)

# Step 6. Chunk Vector 저장
index.add(embeddings)
print(index.ntotal)


# Step 7. 새로운 Chunk 추가
new_chunk = """
제5조 해외 출장
해외 출장 시 항공권과 숙박비는 별도의 해외 출장 규정에 따른다.
"""

new_embedding = model.encode([new_chunk])

new_embedding = np.asarray(
    new_embedding,
    dtype=np.float32
)

print("\n새로운 Chunk 추가 전:", index.ntotal)

index.add(new_embedding)
chunks.append(new_chunk)

print("새로운 Chunk 추가 후:", index.ntotal)

# Step 8. Chunk와 Index 위치 확인
print("\nChunk와 Index 위")

for i, chunk in enumerate(chunks):
    print(f"\nIndex 위치: {i}")
    print(f"Chunk 내용: {chunk[:40]}...")


# Step 9. 결과 검증
assert index.d == dimension
assert index.ntotal == len(chunks)
assert index.ntotal == 5

print("\n최종 Chunk 개수:", len(chunks))
print("최종 저장 Vector 개수:", index.ntotal)

print("\nMini 실습 ③ 완료!")


















