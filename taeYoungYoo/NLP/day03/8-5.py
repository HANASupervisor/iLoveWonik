# ============================================================
# Mini 실습 ① — Pre-trained FastText Keyword Search
# 검색어 입력 → Vector → Similar Word Top-N
# ============================================================

from gensim.models.fasttext import load_facebook_vectors

# ============================================================
# 1. Meta Pre-trained FastText Model 불러오기
# ============================================================

print("FastText Model Loading...")

model = load_facebook_vectors(
    "cc.ko.300.bin"
)

print("FastText Model Loading Complete!")
print("Vector Size:", model.vector_size)


# ============================================================
# 2. 검색 Keyword 입력
# ============================================================

keyword = input("\n검색할 단어를 입력하세요: ").strip()


# ============================================================
# 3. Keyword Vector 생성
# ============================================================

vector = model[keyword]

print("\n검색 Keyword:", keyword)
print("Vector Shape:", vector.shape)


# ============================================================
# 4. Vocabulary 등록 여부 확인
# ============================================================

if keyword in model.key_to_index:
    print("Vocabulary 등록 여부: 등록된 단어")
else:
    print("Vocabulary 등록 여부: 미등록 단어(OOV)")
    print("→ FastText Subword를 이용하여 Vector 생성")


# ============================================================
# 5. 유사 단어 검색
# ============================================================

results = model.most_similar(
    keyword,
    topn=10
)


# ============================================================
# 6. 검색 결과 출력
# ============================================================

print()
print("=" * 50)
print(f"'{keyword}'와 유사한 단어 Top-10")
print("=" * 50)

for rank, (word, score) in enumerate(results, start=1):

    print(
        f"{rank:2d}. "
        f"{word:15s} "
        f"Similarity: {score:.4f}"
    )