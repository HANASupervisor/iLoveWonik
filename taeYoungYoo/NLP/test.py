# ============================================================
# Mini 실습 ① — Pre-trained FastText Keyword Search
# 검색어 입력 → Vector → Similar Word Top-N
# ============================================================

from gensim.models import FastText
import fasttext.util


# ============================================================
# 1. 한국어 Pre-trained FastText 모델 다운로드
# ============================================================

fasttext.util.download_model(
    "ko",
    if_exists="ignore"
)

print("한국어 FastText 모델 다운로드 완료")


# ============================================================
# 2. Meta Pre-trained FastText Model 불러오기
# ============================================================

print("FastText Model Loading...")

model = FastText.load_fasttext_format(
    "cc.ko.300.bin"
)

print("FastText Model Loading Complete!")
print("Vector Size:", model.wv.vector_size)


# ============================================================
# 3. 검색 Keyword 입력
# ============================================================

keyword = input("\n검색할 단어를 입력하세요: ").strip()


# ============================================================
# 4. Keyword Vector 생성
# ============================================================

vector = model.wv[keyword]

print("\n검색 Keyword:", keyword)
print("Vector Shape:", vector.shape)


# ============================================================
# 5. Vocabulary 등록 여부 확인
# ============================================================

if keyword in model.wv.key_to_index:
    print("Vocabulary 등록 여부: 등록된 단어")
else:
    print("Vocabulary 등록 여부: 미등록 단어(OOV)")
    print("→ FastText Subword를 이용하여 Vector 생성")


# ============================================================
# 6. 유사 단어 검색
# ============================================================

results = model.wv.most_similar(
    keyword,
    topn=10
)


# ============================================================
# 7. 검색 결과 출력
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

