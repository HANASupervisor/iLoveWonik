from gensim.models import Word2Vec


# ------------------------------------------------------------
# Step 1. Raw Text 준비
# ------------------------------------------------------------

texts = [
    "나는 자연어 처리를 공부한다",
    "나는 머신러닝을 공부한다",
    "딥러닝은 자연어 처리에 사용된다",
    "머신러닝과 딥러닝은 인공지능 기술이다",
    "자연어 처리는 텍스트를 분석한다",
    "인공지능은 데이터를 학습한다"
]


# ------------------------------------------------------------
# Step 2. Tokenization
# ------------------------------------------------------------

sentences = [text.split() for text in texts]

print("=== Tokenized Sentences ===")

for sentence in sentences:
    print(sentence)


# ------------------------------------------------------------
# Step 3. Word2Vec Model 학습
# ------------------------------------------------------------

model = Word2Vec(
    sentences=sentences,
    vector_size=50,
    window=3,
    min_count=1,
    workers=1,
    sg=1,
    seed=42
)


# ------------------------------------------------------------
# Step 4. Vocabulary 확인
# ------------------------------------------------------------

vocab = list(model.wv.index_to_key)

print()
print("=== Vocabulary ===")
print(vocab)

print()
print("Vocabulary Size:", len(vocab))


# ------------------------------------------------------------
# Step 5. Similar Word Search 함수
# ------------------------------------------------------------

def similar_words(model, word, topn=5):

    # Vocabulary Check
    if word not in model.wv.key_to_index:
        print(f"'{word}'는 모델의 Vocabulary에 없습니다.")
        return []

    # Similar Word Search
    results = model.wv.most_similar(
        word,
        topn=topn
    )

    return results


# ------------------------------------------------------------
# Step 6. 첫 번째 Word 검색
# ------------------------------------------------------------

word = "자연어"

print()
print(f"검색 Word: {word}")

results = similar_words(
    model,
    word,
    topn=5
)

print(f"'{word}'와 유사한 단어 Top-5")
print("-" * 30)

for rank, (similar_word, score) in enumerate(
    results,
    start=1
):
    print(
        f"{rank}. "
        f"{similar_word:10s} "
        f"{score:.4f}"
    )


# ------------------------------------------------------------
# Step 7. 두 번째 Word 검색
# ------------------------------------------------------------

word = "인공지능"

print()
print(f"검색 Word: {word}")

results = similar_words(
    model,
    word,
    topn=5
)

print(f"'{word}'와 유사한 단어 Top-5")
print("-" * 30)

for rank, (similar_word, score) in enumerate(
    results,
    start=1
):
    print(
        f"{rank}. "
        f"{similar_word:10s} "
        f"{score:.4f}"
    )


# ------------------------------------------------------------
# Step 8. 나만의 Word 3개 검색
# ------------------------------------------------------------

my_words = [
    "자연어",
    "인공지능",
    "공부한다"
]

for word in my_words:

    print()
    print("=" * 40)
    print(f"검색 Word: {word}")
    print("=" * 40)

    results = similar_words(
        model,
        word,
        topn=5
    )

    for rank, (similar_word, score) in enumerate(
        results,
        start=1
    ):
        print(
            f"{rank}. "
            f"{similar_word:10s} "
            f"{score:.4f}"
        )


# ------------------------------------------------------------
# Step 9. Vocabulary에 없는 Word 검색
# ------------------------------------------------------------

word = "ChatGPT"

print()
print("=" * 40)
print(f"검색 Word: {word}")
print("=" * 40)

results = similar_words(
    model,
    word,
    topn=5
)


# ------------------------------------------------------------
# Step 10. Top-N 변경
# ------------------------------------------------------------

word = "자연어"

print()
print("=== Top-3 ===")

results_top3 = similar_words(
    model,
    word,
    topn=3
)

for rank, (similar_word, score) in enumerate(
    results_top3,
    start=1
):
    print(
        f"{rank}. "
        f"{similar_word:10s} "
        f"{score:.4f}"
    )


print()
print("=== Top-5 ===")

results_top5 = similar_words(
    model,
    word,
    topn=5
)

for rank, (similar_word, score) in enumerate(
    results_top5,
    start=1
):
    print(
        f"{rank}. "
        f"{similar_word:10s} "
        f"{score:.4f}"
    )