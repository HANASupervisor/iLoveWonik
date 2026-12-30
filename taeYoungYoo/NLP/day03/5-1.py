from gensim.models import Word2Vec

# 2. Tokenized Corpus 준비
sentences = [
    ["나는", "자연어", "처리", "공부"],
    ["나는", "머신러닝", "공부"],
    ["딥러닝", "자연어", "처리"],
    ["머신러닝", "딥러닝", "인공지능"],
    ["자연어", "처리", "인공지능"]
]

# 3. 데이터 구조 확인
print(sentences[0])

# 4. 하나의 토큰
print(sentences[0][1]) # 자연어

# word2vec model 생성 및 학습
model = Word2Vec(
    sentences=sentences,
    vector_size = 50,
    window=3,
    min_count = 1,
    workers = 1,
    sg=1
)

# vocabulary 확인
print(model.wv.index_to_key)

# word vector 가져오기
vector = model.wv['자연어']
print(vector)

# Vector shape 확인
print(vector.shape)