from sklearn.feature_extraction.text import CountVectorizer

# 1. Documents 준비
docs = [
    'AI is fun',
    'I love Python',
    'Python is great'
]

# 2.CountVectorizer 생성
vectorizer = CountVectorizer()

# 3. Vocabulary 학습 + DTM 생성
x = vectorizer.fit_transform(docs)

# 4. x 정보 확인
print('X Type')
print(type(x))

print('\nX Shape:')
print(x.shape)

# 5. Vocabulary 확인
print('\nVocabulary:')
print(vectorizer.vocabulary_)

# 6. Feature 순서 확인
print("\nFeature Names:")
print(vectorizer.get_feature_names_out())

# DTM 확인
print('\nDTM:')
print(x.toarray())