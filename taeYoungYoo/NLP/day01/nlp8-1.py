# 전체  NLP Pipeline 완성
import re
from konlpy.tag import Okt
from collections import Counter

# Step 1. Raw Text
text = """
인공지능 기술은 우리 생활을 빠르게 변화시키고 있습니다.
자연어 처리 기술은 인공지능의 중요한 기술입니다.
최근에는 Transformer와 생성형 AI 기술이
다양한 서비스에 활용되고 있습니다.
인공지능 기술의 발전 가능성은 매우 큽니다.
"""

# Step 2. Text Cleaning
clean_text = re.sub(
    r"[^가-힣a-zA-Z0-9\s]",
    " ",
    text
)

clean_text = re.sub(
    r"\s+",
    " ",
    clean_text
).strip()

# Step 3. 형태소 분석
okt = Okt()
nouns = okt.nouns(clean_text)

# Step 4. Stopword 제거
stopwords = [
    '것',
    '수',
    '등',
    '및',
    '더',
    '매우'
] 

filtered_tokens = [
    token
    for token in nouns
    if token not in stopwords
]

# Step 5. 짧은 Token 제거
min_len = 2
filtered_tokens = [
    token
    for token in filtered_tokens
    if len(token) >= min_len
]


# Step 6. Frequency Analysis
word_counts = Counter(filtered_tokens)


# Step 7. Top Keywords
top_keywords = word_counts.most_common(5)

# 결과 확인
print("=== Raw Test ===")
print(text)

print('\n=== Clean Text ===')
print(clean_text)

print('\n=== Nouns ===')
print(nouns)

print("\n=== Filtered Tokens ===")
print(filtered_tokens)

print("\n=== Top Keywords ===")
for word, count in top_keywords:
    print(f"{word}: {count}")