from konlpy.tag import Okt

# 1. 형태소 분석기 생성
okt = Okt()

# 2. 분석할 문장
text = "인공지능 기술이 빠르게 발전하고 있습니다"
print(text)

# 3. 형태소 분석
morphs = okt.morphs(text)
print(f"morphs: {morphs}")

# 4. 명사 추출
nouns = okt.nouns(text)

# 5. 형태소 + 품사 분석
pos = okt.pos(text)

# 6. 결과 출력
print(f"nouns: {nouns}")
print(f"pos: {pos}")