import numpy as np
import pandas as pd

# Step 1. Document 준비
documents = [
    '나는 AI를 공부한다',
    '나는 파이썬을 공부한다',
    'AI는 재미있다.'
] 

print('Documents')
for i, doc in enumerate(documents, start=1):
    print(f"D{i}: {doc}")

# Step 2. Tokenization
tokenized_docs = []

for doc in documents:
    tokens = doc.split()
    tokenized_docs.append(tokens)

print('\nTokenized Documents')
print(tokenized_docs)

# Step 3. Vocabulary 생성
vocab = []

for tokens in tokenized_docs:
    for word in tokens:
        if word not in vocab:
            vocab.append(word)


print('\nVocabulary')
print(vocab)

print('\nVocabulary Size')
print(len(vocab))

# Step 4. Document -> Vector
dtm = []

for tokens in tokenized_docs:
    vector = []
    for word in vocab:
        count = tokens.count(word)
        vector.append(count)
    dtm.append(vector)

# Step 5. Vector 확인
print('\nDocument Vectors')

for i, vector in enumerate(dtm, start = 1):
    print(f"D{i}: {vector}")

# Step 6. Matrix 변환
dtm_matrix = np.array(dtm)

print("\nDTM Matrix")
print(dtm_matrix)

# Step 7. Shape 확인
print('\nDTM Shape')
print(dtm_matrix.shape)

# Step 8. DataFrame으로 표현
df = pd.DataFrame(
    dtm_matrix,
    columns=vocab,
    index=['D1', 'D2', 'D3']
)

print('\nDTM DataFrame')
print(df)

# Step 9. Sparse 특징 확인
zero_count = np.sum(dtm_matrix == 0)
total_count = dtm_matrix.size
zero_ratio = zero_count / total_count

print("\n전체 Value 수:", total_count)
print("0의 개수:", zero_count)
print("0의 비율:", round(zero_ratio * 100, 1), "%")

