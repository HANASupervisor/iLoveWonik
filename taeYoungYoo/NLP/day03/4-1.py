# 1. 문장 준비
sentence = '나는 오늘 공원에서 책을 읽었다'

print('1. 원본 문장')
print(sentence)

# 2. Tokenization
tokens = sentence.split()
print("2. Tokenization")
print(tokens)

# 3. Token Index 확인
print('3. Token Index')
for index, token in enumerate(tokens):
    print(f"Index {index} : {token}")

# 4. Window Size 설정
window_size = 1
print('4. Window Size')
print(window_size)

# 5. Center Word / Context Word 찾기
print('5. Center / Context Word 찾기')

for center_index in range(len(tokens)):
    # 현재 Center Word
    center_word = tokens[center_index]

    # Context 범위 계산
    start = max(0, center_index-window_size)
    end = min(len(tokens), center_index + window_size + 1)

    context_words = []

    # Center 주변 단어 찾기
    for context_index in range(start, end):
        # 자기 자신은 Context에서 제외
        if context_index != center_index:
            context_words.append(tokens[context_index])

    print(f"Center: {center_word:<5}"
          f" -> Context: {context_words}")

# 6. 특정 Center Word 확인
center_index = 2
center_word = tokens[center_index]

start = max(
    0,
    center_index - window_size
)

end = min(
    len(tokens),
    center_index + window_size + 1
)

context_words = []

for context_index in range(start, end):

    if context_index != center_index:
        context_words.append(
            tokens[context_index]
        )


print("\n" + "=" * 60)
print("6. 특정 Center Word 확인")
print("=" * 60)

print("Center Word :", center_word)
print("Context     :", context_words)



