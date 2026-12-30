from sentence_transformers import SentenceTransformer

# --------------------------------------
# Step 1. Chunk 준비
# --------------------------------------

chunk = "RAG는 검색과 생성을 결합하는 기술입니다."

print("1. Chunk")
print(chunk)

# --------------------------------------
# Step 2. Embedding Model 로드
# --------------------------------------

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

print("\n2. Embedding Model 로드 완료")

# --------------------------------------
# Step 3. Chunk Embedding
# --------------------------------------

vector = model.encode(chunk)

print("\n3. Embedding 완료")

# --------------------------------------
# Step 4. Vector 출력
# --------------------------------------

print("\n4. Vector")
print(vector)

# --------------------------------------
# Step 5. Vector 정보 확인
# --------------------------------------

print("\n5. Vector 정보")

print("Type:", type(vector))
print("Shape:", vector.shape)
print("Length:", len(vector))

# --------------------------------------
# Step 6. Vector 일부 값 확인
# --------------------------------------

print("\n6. Vector 일부 값")

print("앞 10개:", vector[:10])
print("뒤 10개:", vector[-10:])

# --------------------------------------
# Step 7. 결과 정리
# --------------------------------------

print("\n7. 실습 결과")

print("Chunk 개수: 1")
print("Vector 개수: 1")
print("Vector 차원:", len(vector))

print("\n첫 Chunk Embedding 실습 완료!")