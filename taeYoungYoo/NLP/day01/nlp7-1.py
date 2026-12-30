# stopwords 기본적인 매커니즘
# 1. Token 준비
from collections import Counter
tokens = [
    '오늘',
    '날씨',
    '날씨',
    '정말',
    '매우',
    '좋다'
]

# 2. Stopword 정의
stopwords = [
    '정말', 
    '매우'
]

# 3. Stopword 제거
filtered_tokens = [
    token for token in tokens
    if token not in stopwords
]

# 4. 단어 빈도 계산
counts = Counter(filtered_tokens)

# 5. 결과 확인
print('Filtered Tokens')
print(filtered_tokens)

# 6. Top 3 확인
print('\nTop 3 Words')
print(counts)
print(counts.most_common(2))

