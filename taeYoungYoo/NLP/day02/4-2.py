from sklearn.feature_extraction.text import CountVectorizer

# 1. 학습 Documents
docs = [
    "AI is fun",
    "I love Python",
    "Python is great"
]

# 2. CountVectorizer 생성
vectorizer = CountVectorizer()

# 3. 학습 데이터로 Vocabulary 생성 + DTM 생성
x = vectorizer.fit_transform(docs)

# 4. Vocabulary 확인
print("Vocabulary:")
print(vectorizer.vocabulary_)

print('\nFeature Name:')
print(vectorizer.get_feature_names_out())

print('\nTrain DTM:')
print(x.toarray())

# 5. 새로운 문장 준비
new_docs = [
    "Python is fun",
    "I love AI"
]

# 6. 새로운 문장은 transform()만 사용
x_new = vectorizer.transform(new_docs)

# 7. 결과 확인
print('\nNew DTM:')
print(x_new.toarray())

# 8. Shape비교
print("\nTrain Shape:", x.shape)
print("New Shape:", x_new.shape)