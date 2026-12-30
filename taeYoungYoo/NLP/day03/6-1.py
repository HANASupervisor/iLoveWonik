# Mini 실습 ① — 두 단어의 Similarity 확인

from gensim.models import Word2Vec

# 1. Corpus 준비
sentences = [
    ["나는", "자연어", "처리", "공부"],
    ["나는", "머신러닝", "공부"],
    ["나는", "딥러닝", "공부"],
    ["딥러닝", "자연어", "처리"],
    ["머신러닝", "자연어", "처리"],
    ["머신러닝", "딥러닝", "인공지능"],
    ["자연어", "처리", "인공지능"]
]

# 2. Word2Vec 학습
model = Word2Vec(
    sentences=sentences,
    vector_size=50,
    window=3,
    min_count=1,
    workers=1,
    sg=1
)

# 3. 비교할 단어
word1 = "머신러닝"
word2 = "딥러닝"

# 4. Similarity 계산
score = model.wv.similarity(
    word1,
    word2
)

# 5. 결과 출력
print(word1, "↔", word2)
print("Similarity:", score)