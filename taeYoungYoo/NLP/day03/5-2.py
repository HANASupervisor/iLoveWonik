from gensim.models import Word2Vec


# 1. 동일한 Corpus 준비
sentences = [
    ["나는", "자연어", "처리", "공부"],
    ["나는", "머신러닝", "공부"],
    ["딥러닝", "자연어", "처리"],
    ["머신러닝", "딥러닝", "인공지능"],
    ["자연어", "처리", "인공지능"]
]


# 2. Model A
# vector_size = 50
model_50 = Word2Vec(
    sentences=sentences,
    vector_size=50,
    window=3,
    min_count=1,
    workers=1,
    sg=1
)


# 3. Model B
# vector_size만 50 → 100으로 변경
model_100 = Word2Vec(
    sentences=sentences,
    vector_size=100,
    window=3,
    min_count=1,
    workers=1,
    sg=1
)


# 4. Word Vector 가져오기
vector_50 = model_50.wv["자연어"]
vector_100 = model_100.wv["자연어"]

print("vector_50 :", vector_50)
print("vector_100 : ", vector_100)


# 5. Shape 비교
print("Model 50 :", vector_50.shape)
print("Model 100:", vector_100.shape)