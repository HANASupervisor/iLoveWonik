# Mini 실습 ② — Python으로 Matrix 표현하기

import numpy as np
import pandas as pd

# 1. Document 준비
documents = [
    "나는 AI를 공부한다",
    "나는 파이썬을 공부한다",
    "AI는 재미있다"
]

# 2. Tokenization
tokenized_docs = []

for doc in documents:
    tokens = doc.split()
    tokenized_docs.append(tokens)

# 3. Vocabulary 생성
vocab = []

for tokens in tokenized_docs:
    for word in tokens:
        if word not in vocab:
            vocab.append(word)

# 4. DTM 생성
dtm = []

for tokens in tokenized_docs:
    vector = []

    for word in vocab:
        count = tokens.count(word)
        vector.append(count)

    dtm.append(vector)

# 5. NumPy Matrix 변환
dtm_matrix = np.array(dtm)

# 6. 결과 확인
print("Vocabulary")
print(vocab)

print("\nDTM")
print(dtm_matrix)

print("\nShape")
print(dtm_matrix.shape)

# 7. DataFrame으로 표현
df = pd.DataFrame(
    dtm_matrix,
    columns=vocab,
    index=["D1", "D2", "D3"]
)

print("\nDTM DataFrame")
print(df)