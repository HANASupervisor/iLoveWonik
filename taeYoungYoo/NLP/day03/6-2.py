from gensim.models import Word2Vec

# 1. Corpus 준비
sentences = [
    ["나는", "자연어", "처리", "공부"],
    ["나는", "머신러닝", "공부"],
    ["딥러닝", "자연어", "처리"],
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

# 3. 검색할 단어
search_word = '자연어'

# 4. Vocabulary 확인
print(search_word in model.wv)

# 5. Top-3 유사 단어 검색
result = model.wv.most_similar(
    positive=search_word,
    topn=3
)

# 6. 결과 출력
for word, score in result:
    print(word, score)