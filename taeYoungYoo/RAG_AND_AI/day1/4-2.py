import faiss
import numpy as np

from sentence_transformers import SentenceTransformer

# Step 1. Embedding Model 준비
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

dimension = model.get_sentence_embedding_dimension()
print("Embedding Dimension:", dimension) # 384

# Step 2. FAISS Index 생성
index = faiss.IndexFlatL2(dimension)
print("Index 생성 완료")
print("초기 Vector 개수:", index.ntotal) #  0

# Step 3. 문장 5개 준비
texts = [
    "출장 규정에 대해 알려주세요.",
    "연차 사용 방법이 궁금합니다.",
    "복지 제도는 무엇인가요?",
    "사내 교육 일정이 어떻게 되나요?",
    "보안 정책에 대해 알려주세요."
]

# Step 4. Embedding 생성
embeddings = model.encode(texts)
print(type(embeddings))
embeddings = np.asarray(
    embeddings,
    dtype=np.float32
)
print(type(embeddings))

print("Embedding Shape:", embeddings.shape) # (5, 384)

# Step 5. Vector 5개 추가
print("추가 전:", index.ntotal)
index.add(embeddings) # 변환된 벡터를 FAISS에 저장
print("첫 번째 추가 후:", index.ntotal)

# Step 6. 새로운 문장 2개 준비
new_texts = [
    "지출 결의서 작성 방법은?",
    "외부 출장 신청 절차는?"
]


new_embeddings = model.encode(new_texts) # 문장을 벡터로 변환하는 함수

new_embeddings = np.asarray(
    new_embeddings,
    dtype=np.float32
)

print("New Embedding Shape:", new_embeddings.shape)


# ---------------------------------
# Step 7. 새로운 Vector 2개 추가
# ---------------------------------

print("추가 전:", index.ntotal)

index.add(new_embeddings)

print("두 번째 추가 후:", index.ntotal)


# ---------------------------------
# Step 8. 저장 결과 확인
# ---------------------------------

assert index.d == dimension
assert index.ntotal == 7

print("최종 저장된 Vector 개수:", index.ntotal)

print("Mini 실습 ② 완료!")
