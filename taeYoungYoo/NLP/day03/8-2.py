# Mini 실습 ② — Similarity와 Visualization 함께 보기

import numpy as np
import matplotlib.pyplot as plt

from gensim.models import Word2Vec
from sklearn.decomposition import PCA

plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.family'] = "Malgun Gothic"

# 1. Corpus
texts = [
    "나는 자연어 처리를 공부한다",
    "나는 머신러닝을 공부한다",
    "딥러닝은 자연어 처리에 사용된다",
    "머신러닝과 딥러닝은 인공지능 기술이다",
    "자연어 처리는 텍스트를 분석한다",
    "인공지능은 데이터를 학습한다"
]

# 2. Tokenization
sentences = [text.split() for text in texts]

# 3. Word2Vec
model = Word2Vec(
    sentences=sentences,
    vector_size=50,
    window=3,
    min_count=1,
    workers=1,
    sg=1,
    seed=42
)

# 4. 기준 Word
target_word = "자연어"

# 5. Vocabulary Check
if target_word not in model.wv.key_to_index:
    print(f"'{target_word}'는 Vocabulary에 없습니다.")

else:
    # 6. Similar Word Search
    results = model.wv.most_similar(
        target_word,
        topn=5
    )

    print(f"'{target_word}'와 유사한 단어 Top-5")
    print("-" * 30)

    for rank, (word, score) in enumerate(results, start=1):
        print(f"{rank}. {word:10s} {score:.4f}")

    # 7. Visualization 대상
    selected_words = [target_word] + [
        word for word, score in results
    ]

    # 8. Word Vector
    vectors = np.array([
        model.wv[word]
        for word in selected_words
    ])

    # 9. PCA
    pca = PCA(n_components=2)
    vectors_2d = pca.fit_transform(vectors)

    # 10. Scatter Plot
    plt.figure(figsize=(8, 6))

    plt.scatter(
        vectors_2d[:, 0],
        vectors_2d[:, 1]
    )

    # 11. Word Label
    for i, word in enumerate(selected_words):
        plt.annotate(
            word,
            (vectors_2d[i, 0], vectors_2d[i, 1])
        )

    plt.xlabel("PC1")
    plt.ylabel("PC2")
    plt.title(
        f"Similarity + Visualization: {target_word}"
    )

    plt.show()