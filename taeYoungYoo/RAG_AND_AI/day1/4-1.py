import faiss
import numpy as np

from sentence_transformers import SentenceTransformer

# Step1. Embedding Model 준비
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


# Step 2. Dimension 확인
dimension = model.get_sentence_embedding_dimension()
print("Embedding Dimension:", dimension) # 384


# Step 3. 실제 문장 Embedding
text = "출장 규정에 대해 알려주세요."
vector = model.encode(text)

print(vector.shape) # (384,)
print(len(vector)) # 384
print(vector.dtype) # float32
# print(vector) # [... 148928e-02 -8.10880028e-03  8.04580227e-02
#  -2.35659536e-02 -4.23473194e-02  4.89589907e-02 -2.01223511e-03
#  -7.14478130e-03 -2.01267432e-02 -1.51233179e-02 -2.25427467e-02
#  -2.60290504e-02  1.81445777e-02 -6.48532854e-03  9.94511880e-03
#  -2.07265392e-02 -2.76817959e-02  3.56283411e-02  6.74248338e-02
#  -8.88309628e-03 -4.00576964e-02  3.97504158e-02  2.97623943e-03
#  -1.80612374e-02 -2.14842949e-02 -3.07608359e-02  1.43172126e-02]


# Step 4. FAISS Index 생성
index = faiss.IndexFlatL2(dimension)
print("FAISS Index 생성 완료")


# Step 5. Index 속성 확인
print("Index Dimension:", index.d) # 384
print("Index Trained", index.is_trained) # True
print("Stored Vectors", index.ntotal) # 0


# Step 6. 추가 Dimension 실험
index_128 = faiss.IndexFlatL2(128)
index_384 = faiss.IndexFlatL2(384)
index_768 = faiss.IndexFlatL2(768)

print("128 Index Dimension:", index_128.d)
print("384 Index Dimension:", index_384.d)
print("768 Index Dimension:", index_768.d)

# Step 7. 실습 결과 확인
assert index.d == dimension
assert index.is_trained
assert index.ntotal == 0

# mini 실습 1 완료

