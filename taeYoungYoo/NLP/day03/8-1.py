from gensim.models import Word2Vec

# 1. Raw Text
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

# 3. Word2Vec Training
model = Word2Vec(
    sentences = sentences,
    vector_size=50,
    window=3,
    min_count=1,
    workers=1,
    sg=1,
    seed=42
)

# 4. Vocabulary
vocab = list(model.wv.index_to_key)

# 5. Word Vector
word = '자연어'

if word in model.wv.key_to_index:
    vector = model.wv[word]
    print(f"단어: {word}")
    print(f"Vector Shape: {vector.shape}")
    print(f"Vector: {vector}")


# 6. Similarity
if '자연어' in model.wv.key_to_index and '나는' in model.wv.key_to_index:
    similarity = model.wv.similarity('자연어', '나는')
    print("\nSimilarity:", similarity)

# 7. Similar Word Search
if word in model.wv.key_to_index:
    results = model.wv.most_similar(word, topn=5)

    print(f"\n{word}와 유사한 Top = 5")

    for rank, (similar_word, score) in enumerate(results, start=1):
        print(f"{rank}. {similar_word} {score}")