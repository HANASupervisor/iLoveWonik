# ============================================================
# Mini 실습 ① — Pre-trained FastText Keyword Search
# crawl-300d-2M.vec 사용
#
# 검색어 입력
# → Word Vector
# → Similar Word Search
# → Top-10 출력
# ============================================================

from gensim.models import KeyedVectors


# ============================================================
# 1. Pre-trained FastText Vector 불러오기
# ============================================================

print("FastText Vector Loading...")

model = KeyedVectors.load_word2vec_format(
    "crawl-300d-2M.vec",
    binary=False
)

print("FastText Vector Loading Complete!")

print("Vector Size:", model.vector_size)
print("Vocabulary Size:", len(model))


# ============================================================
# 2. 검색 Keyword 입력
# ============================================================

keyword = input("\n검색할 영문 단어를 입력하세요: ").strip()


# ============================================================
# 3. Vocabulary 등록 여부 확인
# ============================================================

if keyword in model.key_to_index:

    print("\nVocabulary 등록 여부: 등록된 단어")


    # ========================================================
    # 4. Keyword Vector 생성
    # ========================================================

    vector = model[keyword]

    print("검색 Keyword:", keyword)
    print("Vector Shape:", vector.shape)


    # ========================================================
    # 5. 유사 단어 검색
    # ========================================================

    results = model.most_similar(
        keyword,
        topn=10
    )


    # ========================================================
    # 6. 검색 결과 출력
    # ========================================================

    print()
    print("=" * 55)
    print(f"'{keyword}'와 유사한 단어 Top-10")
    print("=" * 55)

    for rank, (word, score) in enumerate(results, start=1):

        print(
            f"{rank:2d}. "
            f"{word:20s} "
            f"Similarity: {score:.4f}"
        )

else:

    print()
    print(f"'{keyword}'는 Vocabulary에 존재하지 않습니다.")