# Mini 실습 ② — Query를 하나 선택해 보자

import numpy as np
import pandas as pd


# --------------------------------
# 1. 문장과 Token 준비
# --------------------------------

sentence = "그녀는 오늘 학교에 갔다"
tokens = sentence.split()

print("[Tokens]")
print(tokens)


# --------------------------------
# 2. 가상의 Token Vector
# --------------------------------

vectors = {
    "그녀는": np.array([0.8, 0.1]),
    "오늘": np.array([0.2, 0.7]),
    "학교에": np.array([-0.5, 0.6]),
    "갔다": np.array([-0.3, -0.4])
}


# --------------------------------
# 3. Cosine Similarity
# --------------------------------

def cosine_similarity(a, b):

    return np.dot(a, b) / (
        np.linalg.norm(a) *
        np.linalg.norm(b)
    )


# --------------------------------
# 4. Query 선택
# --------------------------------

query_token = "그녀는"
query_vector = vectors[query_token]

print("\n[Query]")
print(query_token, query_vector)


# --------------------------------
# 5. Query와 모든 Token 비교
# --------------------------------

scores = []

for token in tokens:

    key_vector = vectors[token]

    score = cosine_similarity(
        query_vector,
        key_vector
    )

    scores.append(score)


# --------------------------------
# 6. 결과 출력
# --------------------------------

result = pd.DataFrame({
    "Key Token": tokens,
    "Score": scores
})

print("\n[Query-Key Similarity]")
print(result.round(2))


# --------------------------------
# 7. 자기 자신 제외
# --------------------------------

scores_array = np.array(scores)

query_index = tokens.index(query_token)

scores_array[query_index] = -np.inf


# --------------------------------
# 8. 가장 관련 높은 Token
# --------------------------------

best_index = np.argmax(scores_array)

print("\n[Most Related Token]")
print("Query :", query_token)
print("Token :", tokens[best_index])
print("Score :", round(scores_array[best_index], 2))