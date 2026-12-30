# Mini 실습 - Sliding Window 직접 만들기

# 목표
# 1. 문장을 Token으로 분리한다.
# 2. Window Size를 설정한다.
# 3. Target을 한 칸씩 이동한다.
# 4. 각 Target의 Context를 찾는다.
# 5. (Target, Context) Pair를 생성한다.
# 6. Window Size를 변경하여 결과를 비교한다.

# 1. 문장 준비
sentence = '나는 오늘 학교에서 공부를 한다'

print('1. 원본 문장')
print(sentence)

# 2. Token 분리
tokens = sentence.split()
print('2. token 분리')
print(tokens)

for index, token in enumerate(tokens):
    print(f"{index} {token}")

# Window Size 설정
window_size = 2
print("3. Window Size")
print(window_size)

print(
    "\n각 Target의 왼쪽 최대",
    window_size,
    "개 + 오른쪽 최대",
    window_size,
    "개의 단어를 Context로 사용합니다."
)

# 4. Sliding Window 적용
print('4. Sliding Window 결과')

for i, target in enumerate(tokens):
    # Window 시작 위치 계산
    start = max(0, i-window_size)

    # Window 끝 위치 계산
    end = min(len(tokens), i+window_size+1)

    # Context를 저장할 List
    context = []

    # Window 범위 안의 단어 확인
    for j in range(start, end):
        # Target 자기 자신은 Context에서 제외
        if i != j:
            context.append(tokens[j])

    print(f"\nTarget: {target}")
    print(f"Context: {context}")

# 5. 전체 Target / Context 결과 저장
print("5. Target / Context 전체 결과")
results = []

for i, target in enumerate(tokens):
    start = max(0, i - window_size)
    end = min(len(tokens), i + window_size + 1)

    context = []

    for j in range(start, end):
        if i != j:
            context.append(tokens[j])

    results.append({"target": target,
                    'context': context})

# 저장된 결과 출력
for result in results:
    print(f"Target: {result['target']:<6}"
          f"Context: {result['context']}")


# 6. 실제 (Target, Context) Pair 생성
print("6. (Target, Context) Pair 생성")

pairs = []

for i, target in enumerate(tokens):
    start = max(0, i - window_size)
    end = min(len(tokens), i + window_size + 1)

    for j in range(start, end):
        # 자기 자신 제외
        if i != j:
            context_word = tokens[j]

            # Tuple 형태로 저장
            pairs.append(
                (target, context_word)
            )

# 생성된 Pair 출력
for pair in pairs:
    print(pair)

# 7. Pair 개수 확인
print("7. 생성된 Pair 개수")
print("전체 Pair 개수:", len(pairs))


# 8. 특정 Target의 Context 확인
print("8. 특정 Target 확인")

target_word = "학교에서"

print(target_word)

for result in results:
    if result['target'] == target_word:
        print("Context:", result['context'])

# 9. Mini Challenge
# window size = 1
print("\n" + "=" * 60)
print("9. Mini Challenge ① — Window Size = 1")
print("=" * 60)


window_size = 1


for i, target in enumerate(tokens):

    start = max(0, i - window_size)
    end = min(len(tokens), i + window_size + 1)

    context = []

    for j in range(start, end):

        if i != j:
            context.append(tokens[j])

    print(
        f"Target: {target:<6}",
        "→",
        f"Context: {context}"
    )


# ============================================================
# 10. Mini Challenge ②
# Window Size = 3
# ============================================================

print("\n" + "=" * 60)
print("10. Mini Challenge ② — Window Size = 3")
print("=" * 60)


window_size = 3


for i, target in enumerate(tokens):

    start = max(0, i - window_size)
    end = min(len(tokens), i + window_size + 1)

    context = []

    for j in range(start, end):

        if i != j:
            context.append(tokens[j])

    print(
        f"Target: {target:<6}",
        "→",
        f"Context: {context}"
    )


# ============================================================
# 11. Mini Challenge ③
# 나만의 문장 적용
# ============================================================

print("\n" + "=" * 60)
print("11. Mini Challenge ③ — 새로운 문장")
print("=" * 60)


new_sentence = "나는 파이썬으로 자연어 처리를 공부한다"

new_tokens = new_sentence.split()

window_size = 2


print("문장 :", new_sentence)
print("Tokens:", new_tokens)


for i, target in enumerate(new_tokens):

    start = max(0, i - window_size)
    end = min(
        len(new_tokens),
        i + window_size + 1
    )

    context = []

    for j in range(start, end):

        if i != j:
            context.append(new_tokens[j])

    print(
        f"Target: {target:<8}",
        "→",
        f"Context: {context}"
    )