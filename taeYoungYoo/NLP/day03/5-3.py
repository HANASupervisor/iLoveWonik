from gensim.models import Word2Vec


# 1. Tokenized Corpus
sentences = [
    ["나는", "자연어", "처리", "공부"],
    ["나는", "머신러닝", "공부"],
    ["딥러닝", "자연어", "처리"],
    ["머신러닝", "딥러닝", "인공지능"],
    ["자연어", "처리", "인공지능"]
]


# 2. CBOW Model
model_cbow = Word2Vec(
    sentences=sentences,
    vector_size=50,
    window=3,
    min_count=1,
    workers=1,
    sg=0
)


# 3. Skip-gram Model
model_skipgram = Word2Vec(
    sentences=sentences,
    vector_size=50,
    window=3,
    min_count=1,
    workers=1,
    sg=1
)


# 4. Word Vector 가져오기
print(model_cbow.wv.key_to_index)
vector_cbow = model_cbow.wv["자연어"]
vector_skipgram = model_skipgram.wv["자연어"]


# 5. Vector 확인
print("CBOW Vector:")
print(vector_cbow)

print("\nSkip-gram Vector:")
print(vector_skipgram)


# 6. Shape 확인
print("\nCBOW Shape:")
print(vector_cbow.shape)

print("\nSkip-gram Shape:")
print(vector_skipgram.shape)