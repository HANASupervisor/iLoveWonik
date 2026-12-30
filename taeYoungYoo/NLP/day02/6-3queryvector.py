# Mini 실습 ③ — Query Vector 만들기

from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd


# ============================================================
# 1. 기존 문서 준비
# ============================================================

documents = [
    "인공지능이 세상을 바꾸고 있다",
    "데이터 분석은 인공지능의 핵심 기술이다",
    "딥러닝은 데이터로부터 패턴을 학습한다"
]


# ============================================================
# 2. TfidfVectorizer 생성
# ============================================================

vectorizer = TfidfVectorizer()


# ============================================================
# 3. 기존 문서 학습 + TF-IDF 변환
# ============================================================

X = vectorizer.fit_transform(documents)


# ============================================================
# 4. Vocabulary 확인
# ============================================================

features = vectorizer.get_feature_names_out()

print("[Vocabulary]")
print(features)


# ============================================================
# 5. 새로운 Query 준비
# ============================================================

query = "인공지능이 세상을 변화시킬까?"

print("\n[Query]")
print(query)


# ============================================================
# 6. Query → TF-IDF Vector
# 중요: fit_transform()이 아니라 transform()
# ============================================================

query_vec = vectorizer.transform([query])


# ============================================================
# 7. Shape 비교
# ============================================================

print("\n[Shape 비교]")
print("Document Matrix:", X.shape)
print("Query Vector   :", query_vec.shape)


# ============================================================
# 8. Query Vector 확인
# ============================================================

print("\n[Query Vector]")
print(query_vec.toarray())


# ============================================================
# 9. Query Vector → DataFrame
# ============================================================

query_df = pd.DataFrame(
    query_vec.toarray(),
    columns=features,
    index=["Query"]
)

print("\n[Query DataFrame]")
print(query_df.round(3))


# ============================================================
# 10. 0보다 큰 Feature만 확인
# ============================================================

query_weights = query_df.loc["Query"]

query_nonzero = (
    query_weights[query_weights > 0]
    .sort_values(ascending=False)
)

print("\n[Query의 주요 Feature]")

for word, weight in query_nonzero.items():
    print(f"{word}: {weight:.3f}")