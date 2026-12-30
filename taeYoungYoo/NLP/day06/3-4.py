# Mini 실습 ④ — 가상의 Attention Weight 만들기

import numpy as np
import pandas as pd


# --------------------------------
# 1. 문장과 Token
# --------------------------------

sentence = "나는 오늘 학교에서 친구를 만났다"
tokens = sentence.split()

print("[Tokens]")
print(tokens)


# --------------------------------
# 2. Query 선택
# --------------------------------

query_token = "만났다"

print("\n[Query]")
print(query_token)


# --------------------------------
# 3. 가상의 Attention Weight
# --------------------------------

weights = np.array([
    0.05,   # 나는
    0.10,   # 오늘
    0.20,   # 학교에서
    0.50,   # 친구를
    0.15    # 만났다
])


# --------------------------------
# 4. Weight 확인
# --------------------------------

df = pd.DataFrame({
    "Token": tokens,
    "Attention Weight": weights
})

print("\n[Attention Weight]")
print(df)

print(
    "\nWeight Sum:",
    weights.sum()
)


# --------------------------------
# 5. 가장 높은 Weight 찾기
# --------------------------------

best_index = np.argmax(weights)

print("\n[Highest Attention]")
print("Token :", tokens[best_index])
print("Weight:", weights[best_index])


# --------------------------------
# 6. 가상의 Value Vector
# --------------------------------

V = np.array([
    [1.0, 0.0],   # 나는
    [0.0, 1.0],   # 오늘
    [0.5, 0.5],   # 학교에서
    [0.8, 0.2],   # 친구를
    [0.2, 0.8]    # 만났다
])


# --------------------------------
# 7. Weight × Value
# --------------------------------

weighted_values = (
    weights[:, np.newaxis] * V
)

print("\n[Weighted Values]")

for token, value in zip(
    tokens,
    weighted_values
):
    print(token, "→", value)


# --------------------------------
# 8. Weighted Sum
# --------------------------------

output = weights @ V

print("\n[Attention Output]")
print(output)