from gensim.models import Word2Vec
import matplotlib.pyplot as plt

plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.family'] = 'Malgun Gothic'

# 1. 학습된 모델 불러오기
model = Word2Vec.load('word2vec.model')

# 2. 하나의 단어 선택
word = '사과'
vector = model.wv[word]

# 3. Word Vector 가져오기
print(word)
print(vector)

# shape 확인
print(vector.shape)

# 여러 단어 비교
words = ['사과', '바나나', '컴퓨터']

for word in words:
    vector = model.wv[word]
    print(f"{word}: {vector.shape}")

# 8. 모델의 Vector Size 확인
print("Vector Size:", model.wv.vector_size)
