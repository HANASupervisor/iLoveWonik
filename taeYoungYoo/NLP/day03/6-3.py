# Mini 실습 ③ — 나만의 단어 검색

from gensim.models import Word2Vec


# =========================
# 1. Corpus 준비
# =========================

sentences = [
    ["나는", "자연어", "처리", "공부"],
    ["나는", "머신러닝", "공부"],
    ["딥러닝", "자연어", "처리"],
    ["머신러닝", "딥러닝", "인공지능"],
    ["자연어", "처리", "인공지능"]
]


# =========================
# 2. Word2Vec 학습
# =========================

model = Word2Vec(
    sentences=sentences,
    vector_size=50,
    window=3,
    min_count=1,
    workers=1,
    sg=1,
    seed=42
)


# =========================
# 3. Vocabulary 확인
# =========================

print("Vocabulary:")
print(model.wv.index_to_key)


# =========================
# 4. 검색 조건 설정
# =========================

word = "인공지능"
topn = 3


# =========================
# 5. Vocabulary 확인
# =========================

if word in model.wv:

    # =====================
    # 6. 유사 단어 검색
    # =====================

    results = model.wv.most_similar(
        word,
        topn=topn
    )

    # =====================
    # 7. 결과 출력
    # =====================

    print()
    print(f"[{word}] 유사 단어 Top-{topn}")

    for i, (similar_word, score) in enumerate(results, 1):

        print(
            i,
            similar_word,
            round(score, 4)
        )

else:

    print()
    print(
        f"'{word}'는 Vocabulary에 없습니다."
    )