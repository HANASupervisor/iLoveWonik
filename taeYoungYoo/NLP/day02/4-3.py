# Mini 실습 ③ — fit_transform과 transform 비교

from sklearn.feature_extraction.text import CountVectorizer

# ---------------------------------
# 1. Training Data
# ---------------------------------
train_docs = [
    "AI is fun",
    "I love Python"
]

# ---------------------------------
# 2. fit_transform()
# ---------------------------------
vectorizer1 = CountVectorizer()

X_train = vectorizer1.fit_transform(train_docs)

print("=== Training ===")

print("\nVocabulary:")
print(vectorizer1.vocabulary_)

print("\nFeature Names:")
print(vectorizer1.get_feature_names_out())

print("\nTrain DTM:")
print(X_train.toarray())

print("\nTrain Shape:")
print(X_train.shape)


# ---------------------------------
# 3. New Data
# ---------------------------------
new_docs = [
    "Python is fun",
    "I love AI"
]

# ---------------------------------
# 4. transform()
# ---------------------------------
X_new = vectorizer1.transform(new_docs)

print("\n=== New Data : transform() ===")

print("\nFeature Names:")
print(vectorizer1.get_feature_names_out())

print("\nNew DTM:")
print(X_new.toarray())

print("\nNew Shape:")
print(X_new.shape)


# ---------------------------------
# 5. 비교용: 새로운 데이터에 다시 fit
# ---------------------------------
compare_docs = [
    "Python is amazing",
    "Deep learning is fun"
]

vectorizer2 = CountVectorizer()

X_compare = vectorizer2.fit_transform(compare_docs)

print("\n=== 다시 fit_transform() ===")

print("\nNew Vocabulary:")
print(vectorizer2.vocabulary_)

print("\nNew Feature Names:")
print(vectorizer2.get_feature_names_out())

print("\nNew DTM:")
print(X_compare.toarray())

print("\nNew Shape:")
print(X_compare.shape)