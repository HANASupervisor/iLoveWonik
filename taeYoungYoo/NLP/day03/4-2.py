# ============================================================
# 24. Mini 실습 — 여러 Target으로 확장하기
#
# 학습 목표
# 1. Center Word를 선택한다.
# 2. Window Size = 1일 때 Context를 확인한다.
# 3. Window Size = 2로 확장한다.
# 4. Skip-gram의 여러 Target을 만든다.
# 5. 전체 Skip-gram Training Pair를 만든다.
# 6. CBOW와 Skip-gram의 방향을 비교한다.
# ============================================================


# ============================================================
# 1. 문장 준비
# ============================================================

sentence = "나는 오늘 공원에서 책을 읽었다"

print("=" * 60)
print("1. 원본 문장")
print("=" * 60)

print(sentence)


# ============================================================
# 2. Tokenization
# ============================================================

tokens = sentence.split()

print("\n" + "=" * 60)
print("2. Tokenization")
print("=" * 60)

print(tokens)


# ============================================================
# 3. Token Index 확인
# ============================================================

print("\n" + "=" * 60)
print("3. Token Index")
print("=" * 60)

for index, token in enumerate(tokens):
    print(f"Index {index} : {token}")


# ============================================================
# 4. Center Word 선택
# ============================================================

# "공원에서"의 Index
center_index = 2

center_word = tokens[center_index]

print("\n" + "=" * 60)
print("4. Center Word")
print("=" * 60)

print("Center Index :", center_index)
print("Center Word  :", center_word)


# ============================================================
# 5. Window Size = 1
# ============================================================

window_size = 1

start = max(
    0,
    center_index - window_size
)

end = min(
    len(tokens),
    center_index + window_size + 1
)

context_words = []

for i in range(start, end):

    # Center Word 자기 자신 제외
    if i != center_index:
        context_words.append(tokens[i])


print("\n" + "=" * 60)
print("5. Window Size = 1")
print("=" * 60)

print("Center  :", center_word)
print("Context :", context_words)

# ============================================================
# 6. Window Size = 2로 확장
# ============================================================

window_size = 2

start = max(
    0,
    center_index - window_size
)

end = min(
    len(tokens),
    center_index + window_size + 1
)

context_words = []

for i in range(start, end):

    if i != center_index:
        context_words.append(tokens[i])


print("\n" + "=" * 60)
print("6. Window Size = 2")
print("=" * 60)

print("Center  :", center_word)
print("Context :", context_words)

# ============================================================
# 7. Skip-gram 여러 Target 만들기
#
# Center -> Context
# ============================================================

window_size = 2

start = max(
    0,
    center_index - window_size
)

end = min(
    len(tokens),
    center_index + window_size + 1
)

skipgram_pairs = []

for target_index in range(start, end):

    if target_index != center_index:

        target_word = tokens[target_index]

        skipgram_pairs.append(
            (center_word, target_word)
        )


print("\n" + "=" * 60)
print("7. Skip-gram Training Pair")
print("=" * 60)

for center, target in skipgram_pairs:
    print(f"{center} -> {target}")

# ============================================================
# 8. Target 개수 확인
# ============================================================

print("\n" + "=" * 60)
print("8. Target 개수")
print("=" * 60)

print("Center :", center_word)
print("Target 개수 :", len(skipgram_pairs))

# ============================================================
# 9. Window Size 비교
# ============================================================

print("\n" + "=" * 60)
print("9. Window Size 비교")
print("=" * 60)

center_index = 2
center_word = tokens[center_index]


for window_size in [1, 2]:

    start = max(
        0,
        center_index - window_size
    )

    end = min(
        len(tokens),
        center_index + window_size + 1
    )

    targets = []

    for target_index in range(start, end):

        if target_index != center_index:
            targets.append(
                tokens[target_index]
            )

    print()
    print("Window Size :", window_size)
    print("Center      :", center_word)
    print("Targets     :", targets)
    print("Target 수   :", len(targets))

# ============================================================
# 10. 다른 Center Word 확인
# Center = "오늘"
# ============================================================

center_index = 1
center_word = tokens[center_index]

window_size = 2

start = max(
    0,
    center_index - window_size
)

end = min(
    len(tokens),
    center_index + window_size + 1
)

targets = []

for target_index in range(start, end):

    if target_index != center_index:
        targets.append(
            tokens[target_index]
        )


print("\n" + "=" * 60)
print("10. Center = 오늘")
print("=" * 60)

print("Center  :", center_word)
print("Targets :", targets)
print("Target 수 :", len(targets))

# ============================================================
# 11. 문장 첫 번째 단어 확인
# ============================================================

center_index = 0
center_word = tokens[center_index]

window_size = 2

start = max(
    0,
    center_index - window_size
)

end = min(
    len(tokens),
    center_index + window_size + 1
)

targets = []

for target_index in range(start, end):

    if target_index != center_index:
        targets.append(
            tokens[target_index]
        )


print("\n" + "=" * 60)
print("11. 문장 첫 번째 Center")
print("=" * 60)

print("Center  :", center_word)
print("Targets :", targets)

# ============================================================
# 12. 전체 Skip-gram Training Pair
# ============================================================

tokens = [
    "나는",
    "오늘",
    "공원에서",
    "책을",
    "읽었다"
]

window_size = 2

skipgram_pairs = []


for center_index in range(len(tokens)):

    center_word = tokens[center_index]

    start = max(
        0,
        center_index - window_size
    )

    end = min(
        len(tokens),
        center_index + window_size + 1
    )

    for target_index in range(start, end):

        if target_index != center_index:

            target_word = tokens[target_index]

            skipgram_pairs.append(
                (center_word, target_word)
            )


print("\n" + "=" * 60)
print("12. 전체 Skip-gram Training Pair")
print("=" * 60)

for center, target in skipgram_pairs:
    print(f"{center} -> {target}")


print()
print(
    "전체 Training Pair 수:",
    len(skipgram_pairs)
)

# ============================================================
# 13. CBOW Training Sample 생성
# ============================================================

window_size = 2

cbow_pairs = []


for center_index in range(len(tokens)):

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

    cbow_pairs.append(
        (context_words, center_word)
    )


print("\n" + "=" * 60)
print("13. CBOW Training Sample")
print("=" * 60)

for context, center in cbow_pairs:

    print(
        f"{context} -> {center}"
    )

# ============================================================
# 14. 최종 정리
# CBOW / Skip-gram Training Pair 함수
# ============================================================


# ------------------------------------------------------------
# Skip-gram
# Center -> Context
# ------------------------------------------------------------

def make_skipgram_pairs(tokens, window_size):

    pairs = []

    for center_index in range(len(tokens)):

        center_word = tokens[center_index]

        start = max(
            0,
            center_index - window_size
        )

        end = min(
            len(tokens),
            center_index + window_size + 1
        )

        for context_index in range(start, end):

            if context_index != center_index:

                context_word = tokens[context_index]

                pairs.append(
                    (center_word, context_word)
                )

    return pairs


# ------------------------------------------------------------
# CBOW
# Context -> Center
# ------------------------------------------------------------

def make_cbow_pairs(tokens, window_size):

    pairs = []

    for center_index in range(len(tokens)):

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

        pairs.append(
            (context_words, center_word)
        )

    return pairs


# ============================================================
# 실행
# ============================================================

sentence = "나는 오늘 공원에서 책을 읽었다"

tokens = sentence.split()

window_size = 2


skipgram_pairs = make_skipgram_pairs(
    tokens,
    window_size
)

cbow_pairs = make_cbow_pairs(
    tokens,
    window_size
)


# ============================================================
# Skip-gram 결과
# ============================================================

print("=" * 60)
print("Skip-gram")
print("Center -> Context")
print("=" * 60)

for center, context in skipgram_pairs:
    print(center, "->", context)


# ============================================================
# CBOW 결과
# ============================================================

print("\n" + "=" * 60)
print("CBOW")
print("Context -> Center")
print("=" * 60)

for context, center in cbow_pairs:
    print(context, "->", center)


# ============================================================
# 개수 확인
# ============================================================

print("\n" + "=" * 60)
print("Training Data")
print("=" * 60)

print(
    "Skip-gram Pair 수:",
    len(skipgram_pairs)
)

print(
    "CBOW Sample 수:",
    len(cbow_pairs)
)





