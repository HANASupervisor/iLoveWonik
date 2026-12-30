# Mini 실습 ③ — Q/K/V 역할 맞히기

import numpy as np
import pandas as pd


# --------------------------------
# 1. Token 준비
# --------------------------------

sentence = "그녀는 오늘 학교에 갔다"
tokens = sentence.split()

print("[Tokens]")
print(tokens)


# --------------------------------
# 2. 가상의 Q / K / V
# --------------------------------

Q = np.array([
    [ 0.6,  0.2],
    [ 0.1,  0.5],
    [-0.3,  0.4],
    [-0.2, -0.1]
])

K = np.array([
    [ 0.6,  0.1],
    [ 0.0,  0.6],
    [-0.4,  0.3],
    [-0.1, -0.3]
])

V = np.array([
    [ 1.0,  0.0],
    [ 0.0,  1.0],
    [ 0.5,  0.5],
    [-0.5, -0.3]
])


# --------------------------------
# 3. Q / K / V 확인
# --------------------------------

print("\n[Q / K / V]")

for i, token in enumerate(tokens):

    print(f"\nToken : {token}")
    print("Q :", Q[i])
    print("K :", K[i])
    print("V :", V[i])


# --------------------------------
# 4. Query 선택
# --------------------------------

query_index = 0

query_token = tokens[query_index]
query = Q[query_index]

print("\n[Selected Query]")
print("Token :", query_token)
print("Query :", query)


# --------------------------------
# 5. Query와 모든 Key 비교
# --------------------------------

scores = []

for i, token in enumerate(tokens):

    score = np.dot(
        query,
        K[i]
    )

    scores.append(score)


# --------------------------------
# 6. Score 결과
# --------------------------------

result = pd.DataFrame({
    "Key Token": tokens,
    "Score": scores
})

print("\n[Query-Key Score]")
print(result.round(2))


# --------------------------------
# 7. 가장 높은 Score
# --------------------------------

best_index = np.argmax(scores)

print("\n[Highest Score]")
print("Key Token :", tokens[best_index])
print("Score :", round(scores[best_index], 2))


# --------------------------------
# 8. 해당 Token의 Value 확인
# --------------------------------

print("\n[Value]")
print(
    tokens[best_index],
    "Value =",
    V[best_index]
)