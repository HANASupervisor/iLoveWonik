from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd


# ============================================================
# 1. 문서 준비
# ============================================================

documents = [
    "인공지능이 세상을 바꾸고 있다",
    "데이터 분석은 인공지능의 핵심 기술이다",
    "딥러닝은 데이터로부터 패턴을 학습한다"
]


# ============================================================
# 2. TF-IDF Matrix 생성
# ============================================================

vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(documents)


# ============================================================
# 3. Feature 이름 확인
# ============================================================

features = vectorizer.get_feature_names_out()

print("Features")
print(features)


# ============================================================
# 4. DataFrame 변환
# ============================================================

df = pd.DataFrame(
    X.toarray(),
    columns=features,
    index=["문서1", "문서2", "문서3"]
)

print("\n[TF-IDF DataFrame]")
print(df.round(3))


# ============================================================
# 5. 특정 문서 확인
# ============================================================

print("\n[문서1 Weight]")
print(df.loc["문서1"].round(3))


# ============================================================
# 6. 문서1의 0이 아닌 Feature만 확인
# ============================================================

doc1 = df.loc["문서1"]
doc1_nonzero = doc1[doc1 > 0]

print("\n[문서1 - 0보다 큰 Weight]")
print(
    doc1_nonzero
    .sort_values(ascending=False)
    .round(3)
)


# ============================================================
# 7. 특정 단어 비교
# ============================================================

if "데이터" in df.columns:

    print("\n['데이터' Weight 비교]")
    print(df["데이터"].round(3))


# ============================================================
# 8. 문서별 Top 5 Feature
# ============================================================

top_n = 5

for doc_name, row in df.iterrows():

    top_words = (
        row[row > 0]
        .sort_values(ascending=False)
        .head(top_n)
    )

    print(f"\n[{doc_name} 상위 {top_n}개 Feature]")

    for word, weight in top_words.items():
        print(
            f"{word:<15} "
            f"{weight:.3f}"
        )


# ============================================================
# 9. 문서별 Top 1 Feature
# ============================================================

print("\n[문서별 가장 높은 Weight]")

for doc_name, row in df.iterrows():

    top_word = row.idxmax()
    top_weight = row.max()

    print(
        f"{doc_name} → "
        f"{top_word}: {top_weight:.3f}"
    )