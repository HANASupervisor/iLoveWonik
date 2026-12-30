# 
from konlpy.tag import Okt
from collections import Counter

# 1. Okt 객체 생성
okt = Okt()

# 2. 여러 Document 준비
documents = [
    '자연어 처리는 재미있습니다.',
    "AI 기술이 빠르게 발전하고 있습니다.",
    '자연어 처리 기술은 다양한 서비스에 사용됩니다.'
]

# 3. Stopword 정의
stopwords = [
    '기술',
    '사용'
]

# 4. 전체 명사를 저장할 List
all_nouns = []

# 5. 각 Document 처리
for document in documents:
    # 형태소 분석 - 명사 추출
    nouns = okt.nouns(document)

    # 불용어 제거
    filtered = [
        noun
        for noun in nouns
        if noun not in stopwords
    ]

    # 전체 Token List에 추가
    all_nouns.extend(filtered)


# 6. 결과 확인
print("Filtered Nouns")
print(all_nouns)

# 7. 단어 빈도 계산
counts = Counter(all_nouns)

print('\nWord Frequency')
print(counts)


# 8. Top Keywords
top_words = counts.most_common(5)

print(top_words)
