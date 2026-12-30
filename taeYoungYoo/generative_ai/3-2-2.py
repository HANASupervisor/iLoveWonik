from sentence_transformers import SentenceTransformer

# ----------------------------------------
# Step 1. Embedding Model 준비
# ----------------------------------------

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

print("Embedding Model 로드 완료")


# ----------------------------------------
# Step 2. 하나의 Chunk Embedding
# ----------------------------------------

chunks = [
    "RAG는 검색과 생성을 결합합니다.",
    "Embedding은 텍스트를 숫자로 변환합니다.",
    "Vector Store는 벡터를 저장합니다.",
    "Cosine Similarity는 벡터의 유사도를 계산합니다.",
    "Retriever는 관련 문서를 검색합니다."
]

vectors = model.encode(chunks)

print("Chunk 개수:", len(chunks))
print("Vector Shape:", vectors.shape)

vector = model.encode(chunks)

print("\n[1] 하나의 Chunk")
print("Text:", chunks)
print("Vector Shape:", vector.shape)
print("Vector Length:", len(vector))


# ----------------------------------------
# Step 3. 여러 Chunk 준비
# ----------------------------------------

chunks = [
    "RAG는 검색과 생성을 결합하는 기술입니다.",
    "Embedding은 텍스트를 숫자 벡터로 변환합니다.",
    "Vector Store는 벡터를 저장하고 검색합니다."
]

print("\n[2] 여러 Chunk 준비")
print("Chunk 개수:", len(chunks))


# ----------------------------------------
# Step 4. 여러 Chunk Embedding
# ----------------------------------------

vectors = model.encode(chunks)

print("\n[3] 여러 Chunk Embedding")
print("전체 Vector Shape:", vectors.shape)


# ----------------------------------------
# Step 5. Chunk별 Vector Shape
# ----------------------------------------

print("\n[4] Chunk별 Vector Shape")

for i, vector in enumerate(vectors):
    print(f"Chunk {i+1}: {vector.shape}")


# ----------------------------------------
# Step 6. Chunk 개수 변경 실험
# ----------------------------------------

print("\n[5] Chunk 개수 변경 실험")

for n in [1, 2, 3]:

    selected_chunks = chunks[:n]
    selected_vectors = model.encode(selected_chunks)

    print(
        f"Chunk {n}개 -> Shape {selected_vectors.shape}"
    )


# ----------------------------------------
# Step 7. Shape 분해
# ----------------------------------------

print("\n[6] Shape 분해")

num_chunks, embedding_dim = vectors.shape

print("Chunk 개수:", num_chunks)
print("Embedding Dimension:", embedding_dim)


# ----------------------------------------
# Step 8. Chunk와 Vector 연결 확인
# ----------------------------------------

print("\n[7] Chunk와 Vector 연결 확인")

for i, vector in enumerate(vectors):

    print(f"\nChunk {i+1}")
    print("Text:", chunks[i])
    print("Shape:", vector.shape)
    print("Vector Sample:", vector[:5])


# ----------------------------------------
# Step 9. 실습 결과
# ----------------------------------------

print("\n[8] 실습 결과")

print("전체 Chunk 개수:", len(chunks))
print("전체 Vector Shape:", vectors.shape)
print("Embedding Dimension:", embedding_dim)

print("\nMini 실습 ② 완료!")