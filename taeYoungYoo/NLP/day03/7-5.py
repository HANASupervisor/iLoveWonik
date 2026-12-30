# Pre-trained Word2Vec + PCA
# Google News Pre-trained Word2Vec

import gensim.downloader as api
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt
import numpy as np

print("Pre-trained Word2Vec Model Loading...")

model = api.load('word2vec-google-news-300')
print("Model Loading Complete")
print("Vector Size:", model.vector_size)

# 사용할 단어
words = [
    "apple",
    "banana",
    "strawberry",
    "grape",
    "computer",
    "technology",
    "data",
    "analysis",
    "machine",
    "learning"
]

# Vocabulary 확인
print("\n === Vocabulary Check ===")
for word in words:
    print(word, word in model)

# Word Vector 가져오기
word_vectors = np.array([
    model[word]
    for word in words
])

# PCA 전 Shape
print("\nBefore PCA:", word_vectors.shape)
print("apple Vector Shape:", model['apple'].shape)

# PCA 2차원 변환
pca = PCA(n_components=2)
vectors_2d = pca.fit_transform(word_vectors)

# PCA 후 Shape
print("After PCA:", vectors_2d.shape)

# Scatter Plot
plt.figure(figsize=(10, 7))

plt.scatter(
    vectors_2d[:, 0],
    vectors_2d[:, 1],
    s=100
)

# Word Label
for i, word in enumerate(words):
    x, y = vectors_2d[i]
    plt.annotate(
        word, (x, y),
        fontsize = 12,
        xytext=(5, 5),
        textcoords="offset points"
    )

# 10. 그래프 설정
plt.title("Google News Word2Vec (PCA, 2D)")
plt.xlabel('PC1')
plt.ylabel('PC2')
plt.grid(True)
plt.show()

