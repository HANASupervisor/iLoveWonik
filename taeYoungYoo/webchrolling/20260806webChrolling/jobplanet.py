# conda install conda-forge jpype1
from konlpy.tag import Okt

jvm_path = r'C:/Program Files/Eclipse Adoptium/jdk-25.0.4.7-hotspot/bin/server/jvm.dll'

okt = Okt(jvmpath = jvm_path)


text = "아버지 가방에 들어가신다. 이것도 되나욬ᄏᄏᄏ?"
print("1. Default:", okt.pos(text)) # 1. 기본 설정 (norm=False, stem=False)
print("2. Norm True:", okt.pos(text, norm=True, stem=False)) # 2. 정규화만 적용 (norm=True)
print("3. Stem True:", okt.pos(text, norm=False, stem=True)) # 3. 어간 추출만 적용 (stem=True)
print("4. Both True:", okt.pos(text, norm=True, stem=True)) # 4. 정규화 + 어간 추출 모두 적용



from konlpy.tag import Okt
text = """나랏말이 중국과 달라 한자와 서로 통하지 아니하므로,
우매한 백성들이 말하고 싶은 것이 있어도 마침내 제 뜻을 잘 표현하지 못하는 사람이 많다.
내 이를 딱하게 여기어 새로 스물여덟 자를 만들었으니,
사람들로 하여금 쉬 익히어 날마다 쓰는 데 편하게 할 뿐이다."""


okt = Okt(jvmpath = jvm_path)
# morphs(text): 텍스트를 형태소 단위로 나눔
okt_morphs = okt.morphs(text)
print('morphs():\n', okt_morphs)

# 명사만 추출
okt_nouns = okt.nouns(text)
print('nouns():\n', okt_nouns)

# phrases(text): 어절 추출
okt_phrases = okt.phrases(text)
print('phrases():\n', okt_phrases)

# pos(text): 품사를 태깅
okt_pos = okt.pos(text, norm=True, stem=True)
print('pos(norm=True, stem=True):\n', okt_pos)


from wordcloud import WordCloud
from wordcloud import STOPWORDS
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

text = open('alice.txt').read()
STOPWORDS.add('said')
STOPWORDS.add('Alice')
print('STOPWORDS:', STOPWORDS)


img_mask = np.array(Image.open('alice.png'))
wordcloud = WordCloud(width=400, height=400,
                      background_color='white', max_font_size=200,
                      stopwords=STOPWORDS, repeat=True,
                      colormap='inferno', mask=img_mask)

wordcloud = wordcloud.generate(text)

# words: 객체의 비율 정보가 담긴 딕셔너리 반환
print(wordcloud.words_)
plt.figure(figsize=(10, 8))
plt.axis('off')
plt.imshow(wordcloud)
plt.show()

