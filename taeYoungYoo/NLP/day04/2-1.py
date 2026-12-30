# Step 1. Vocabulary 준비
vocab = {
    "<PAD>": 0,
    "<UNK>": 1,
    "영화": 2,
    "재미있다": 3,
    "정말": 4,
    "지루하다": 5,
    "최고다" : 6
}

print(vocab)

# Step 2. Sentence 준비
sentence = '영화 정말 재미있다'
print("Sentence :", sentence)

# Step 3. Tokenization
tokens = sentence.split()
print(tokens)
print(len(tokens))

# Step 4. Token 하나 -> Index
token = '영화'

index = vocab[token]

print("Token :", token)
print("Index :", index)
print(vocab["영화"])
print(vocab["정말"])
print(vocab["재미있다"])

# Step 5. for문으로 Token -> Index
indices = []

for token in tokens:
    index = vocab[token]
    indices.append(index)

print(tokens)
print(indices)

# ============================================
# Step 6. 변환 과정 확인
# ============================================

indices = []

for token in tokens:
    index = vocab[token]

    print(token, "→", index)

    indices.append(index)

print("Index Sequence :", indices)

# ============================================
# Step 7. List Comprehension
# ============================================

indices = [vocab[token] for token in tokens]

print("Indices :", indices)

# ============================================
# Step 8. Vocabulary에 없는 Token
# ============================================

sentence = "영화 정말 최고다"

tokens = sentence.split()

print("Tokens :", tokens)

indices = [vocab[token] for token in tokens]

# ============================================
# Step 9. <UNK> 처리
# ============================================

indices = []

for token in tokens:
    index = vocab.get(token, vocab["<UNK>"])
    indices.append(index)

print("Tokens  :", tokens)
print("Indices :", indices)

# ============================================
# Step 10. List Comprehension + <UNK>
# ============================================

indices = [
    vocab.get(token, vocab["<UNK>"])
    for token in tokens
]

print("Indices :", indices)

# ============================================
# Step 11. 함수 만들기
# ============================================

def text_to_indices(sentence, vocab):

    # Tokenization
    tokens = sentence.split()

    # Token → Index
    indices = [
        vocab.get(token, vocab["<UNK>"])
        for token in tokens
    ]

    return indices

# ============================================
# Step 12. 여러 문장 테스트
# ============================================

sentence1 = "영화 재미있다"
sentence2 = "영화 정말 지루하다"
sentence3 = "배우가 정말 재미있다"

print(text_to_indices(sentence1, vocab))
print(text_to_indices(sentence2, vocab))
print(text_to_indices(sentence3, vocab))


def show_conversion(sentence, vocab):

    tokens = sentence.split()

    indices = [
        vocab.get(token, vocab["<UNK>"])
        for token in tokens
    ]

    print("Sentence :", sentence)
    print("Tokens   :", tokens)

    print("\nToken → Index")

    for token, index in zip(tokens, indices):
        print(f"{token:10} → {index}")

    print("\nIndex Sequence :", indices)

show_conversion(
    "배우가 정말 재미있다",
    vocab
)

