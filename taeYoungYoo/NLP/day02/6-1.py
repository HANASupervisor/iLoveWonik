from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd

# 1. 문서 준비
documents = [
    "인공지능이 세상을 바꾸고 있다",
    '데이터 분석은 인공지능의 핵심 기술이다',
    '딥러닝은 데이터로부터 패턴을 학습한다'
]

# 2. TfidfVectorizer 생성
vectorizer = TfidfVectorizer()

# TF-IDF Matrix 생성
x = vectorizer.fit_transform(documents)

# 4. Matrix Shape 확인
print(f"TF-IDF Matrix Shape: {x.shape}")

# 5. Feature 확인
features = vectorizer.get_feature_names_out()
print(features)

# 6. Array 확인
print(x.toarray())

# 7. DataFrame 생성
df = pd.DataFrame(
    x.toarray(),
    columns=features,
    index=['문서1', '문서2', '문서3']
)

print('TF-IDF DataFrame')
print(df.round(3))

# 8. 문서별 가장 높은 Weight 확인
print("\n문서별 Top Feature")

for doc_name, row in df.iterrows():
    word = row.idxmax()
    weight = row.max()

    print(
        f"{doc_name}"
        f"{word}: {weight:.3f}"
    )