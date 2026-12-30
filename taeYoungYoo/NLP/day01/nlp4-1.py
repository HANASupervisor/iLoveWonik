from collections import Counter

# 공백 Tokenization
text = '나는 학교에 갑니다'

tokens = text.split()

print(text)
print(tokens)
print(len(tokens))


# 2. 조사에 따른 문자열 변화
words = [
    '학교가',
    '학교는',
    '학교를',
    '학교에',
    '학교에서'
]

print('\n[조사가 붙은 표현]')

for word in words:
    print(word)

# 3. 문자열 비교
print('\n[문자열 비교]')

print("학교가 == 학교는 :", "학교가" == "학교는")
print("학교는 == 학교를 :", "학교는" == "학교를")
print("학교를 == 학교에 :", "학교를" == "학교에")

# 동사의 다양한 형태
verbs = [
    "가다",
    "갑니다",
    "갔다",
    "가고",
    "가면"
]

print("\n[동사의 다양한 형태]")

for verb in verbs:
    print(verb)


# 동사 문자열 비교
print("\n[동사 문자열 비교]")

print("가다 == 갑니다 :", "가다" == "갑니다")
print("가다 == 갔다 :", "가다" == "갔다")
print("가다 == 가고 :", "가다" == "가고")
print("가다 == 가면 :", "가다" == "가면")


# 단순 빈도 계산
verbs = [
    "가다",
    "갑니다",
    "갔다",
    "가고",
    "가면",
    "갑니다",
    "갔다"
]

counts = Counter(verbs)
print('\n[문자열 기준 빈도]')
print(counts)


text = "나는 사과를 좋아해 나는 바나나를 좋아해"

word_counts = Counter(text.split())

print(word_counts)
# Counter({'나는': 2, '좋아해': 2, '사과를': 1, '바나나를': 1})

