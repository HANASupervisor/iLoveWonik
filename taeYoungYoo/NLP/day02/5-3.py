# ============================================================
# Mini 실습 ③ — TF-IDF 사고 연습
#
# 목표
# 1. TF를 직접 계산한다.
# 2. DF를 직접 계산한다.
# 3. DF를 이용해 IDF를 계산한다.
# 4. TF × IDF로 TF-IDF를 계산한다.
# 5. 흔한 Term과 특징적인 Term의 차이를 확인한다.
#
# 핵심:
# 현재 Document에서 자주 등장하면서
# 전체 Documents에서는 흔하지 않은 Term은
# TF-IDF가 높아지는 방향을 가진다.
# ============================================================

import math


# ------------------------------------------------------------
# 1. Documents 준비
# ------------------------------------------------------------

documents = [
    "AI AI 기술 데이터",
    "Cloud 기술 서버",
    "NLP 기술 데이터"
]

print("=" * 60)
print("1. Documents")
print("=" * 60)

for i, document in enumerate(documents, start=1):
    print(f"D{i}: {document}")


# ------------------------------------------------------------
# 2. Tokenization
# ------------------------------------------------------------

tokenized_documents = []

for document in documents:
    tokens = document.split()
    tokenized_documents.append(tokens)


print("\n" + "=" * 60)
print("2. Tokenized Documents")
print("=" * 60)

for i, tokens in enumerate(tokenized_documents, start=1):
    print(f"D{i}: {tokens}")


# ------------------------------------------------------------
# 3. Vocabulary 만들기
# ------------------------------------------------------------

vocabulary = set()

for tokens in tokenized_documents:
    vocabulary.update(tokens)

vocabulary = sorted(vocabulary)


print("\n" + "=" * 60)
print("3. Vocabulary")
print("=" * 60)

print(vocabulary)


# ------------------------------------------------------------
# 4. D1의 TF 계산
#
# TF
# → 현재 Document 안에서
#   특정 Term이 몇 번 등장하는가?
# ------------------------------------------------------------

d1 = tokenized_documents[0]

tf_result = {}

for term in vocabulary:
    tf_result[term] = d1.count(term)


print("\n" + "=" * 60)
print("4. D1의 TF")
print("=" * 60)

for term in vocabulary:
    print(f"{term:10s} → TF = {tf_result[term]}")


# ------------------------------------------------------------
# 5. DF 계산
#
# DF
# → 전체 Documents 중에서
#   특정 Term이 몇 개의 Document에 등장하는가?
# ------------------------------------------------------------

df_result = {}

for term in vocabulary:

    df = 0

    for tokens in tokenized_documents:

        if term in tokens:
            df += 1

    df_result[term] = df


print("\n" + "=" * 60)
print("5. DF")
print("=" * 60)

for term in vocabulary:
    print(f"{term:10s} → DF = {df_result[term]}")


# ------------------------------------------------------------
# 6. DF → IDF 방향 확인
#
# DF 낮음 → IDF 높아지는 방향
# DF 높음 → IDF 낮아지는 방향
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("6. DF → IDF 방향")
print("=" * 60)

num_documents = len(documents)

for term in vocabulary:

    df = df_result[term]

    if df == 1:

        direction = "DF 낮음 → IDF 높아지는 방향"

    elif df == num_documents:

        direction = "DF 높음 → IDF 낮아지는 방향"

    else:

        direction = "중간 정도"

    print(
        f"{term:10s}"
        f" DF={df}"
        f" → {direction}"
    )


# ------------------------------------------------------------
# 7. IDF 직접 계산
#
# 교육용 단순 수식:
#
# IDF = log(N / DF)
#
# N  = 전체 Document 수
# DF = Term이 등장한 Document 수
#
# 주의:
# 실제 라이브러리는 smoothing 등의 이유로
# 계산 방식이 조금 다를 수 있다.
# ------------------------------------------------------------

idf_result = {}

for term in vocabulary:

    df = df_result[term]

    idf = math.log(
        num_documents / df
    )

    idf_result[term] = idf


print("\n" + "=" * 60)
print("7. IDF")
print("=" * 60)

for term in vocabulary:

    print(
        f"{term:10s}"
        f" → DF={df_result[term]}"
        f" → IDF={idf_result[term]:.4f}"
    )


# ------------------------------------------------------------
# 8. D1의 TF-IDF 계산
#
# TF-IDF = TF × IDF
# ------------------------------------------------------------

tfidf_result = {}

for term in vocabulary:

    tf = tf_result[term]
    idf = idf_result[term]

    tfidf = tf * idf

    tfidf_result[term] = tfidf


print("\n" + "=" * 60)
print("8. D1의 TF-IDF")
print("=" * 60)

for term in vocabulary:

    print(
        f"{term:10s}"
        f" TF={tf_result[term]}"
        f" / IDF={idf_result[term]:.4f}"
        f" / TF-IDF={tfidf_result[term]:.4f}"
    )


# ------------------------------------------------------------
# 9. TF-IDF가 높은 순서 확인
# ------------------------------------------------------------

sorted_tfidf = sorted(
    tfidf_result.items(),
    key=lambda x: x[1],
    reverse=True
)


print("\n" + "=" * 60)
print("9. D1의 TF-IDF Ranking")
print("=" * 60)

for rank, (term, score) in enumerate(
    sorted_tfidf,
    start=1
):

    print(
        f"{rank}위"
        f" → {term:10s}"
        f" → {score:.4f}"
    )


# ------------------------------------------------------------
# 10. AI vs 기술 비교
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("10. AI vs 기술")
print("=" * 60)


# AI
print("[AI]")

print(
    f"TF      = {tf_result['AI']}"
)

print(
    f"DF      = {df_result['AI']}"
)

print(
    f"IDF     = {idf_result['AI']:.4f}"
)

print(
    f"TF-IDF  = {tfidf_result['AI']:.4f}"
)


print()


# 기술
print("[기술]")

print(
    f"TF      = {tf_result['기술']}"
)

print(
    f"DF      = {df_result['기술']}"
)

print(
    f"IDF     = {idf_result['기술']:.4f}"
)

print(
    f"TF-IDF  = {tfidf_result['기술']:.4f}"
)


# ------------------------------------------------------------
# 11. Case A / Case B 사고 연습
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("11. Case A / Case B")
print("=" * 60)


print("""
[Case A]

현재 Document에서 많이 등장
+
다른 Documents에서는 드물게 등장

TF  ↑
DF  ↓
IDF ↑

결과:
TF-IDF ↑
""")


print("""
[Case B]

현재 Document에서 등장
+
거의 모든 Documents에도 등장

TF  ↑ 가능
DF  ↑
IDF ↓

결과:
TF-IDF 상대적 중요도 ↓
""")


# ------------------------------------------------------------
# 12. 자동으로 중요도 방향 판단하기
# ------------------------------------------------------------

print("=" * 60)
print("12. Term별 중요도 해석")
print("=" * 60)

for term in vocabulary:

    tf = tf_result[term]
    df = df_result[term]
    score = tfidf_result[term]

    # D1에 없는 단어
    if tf == 0:

        message = "D1에 등장하지 않음"

    # D1에 있고 모든 문서에 등장
    elif df == num_documents:

        message = (
            "여러 Document에서 흔함 "
            "→ 상대적 중요도 낮음"
        )

    # D1에 있고 하나의 문서에만 등장
    elif df == 1:

        message = (
            "특정 Document에 등장 "
            "→ 특징적인 Term"
        )

    else:

        message = (
            "일부 Document에 등장"
        )

    print(
        f"{term:10s}"
        f" TF-IDF={score:.4f}"
        f" → {message}"
    )


# ------------------------------------------------------------
# 13. 최종 정리
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("13. Mini 실습 핵심")
print("=" * 60)

print("""
TF
현재 Document에서 얼마나 자주 등장하는가?
        +
IDF
전체 Documents에서는 얼마나 희소한가?
        ↓
TF × IDF
        ↓
TF-IDF


핵심 관계

TF ↑ + DF ↓
        ↓
      IDF ↑
        ↓
    TF-IDF ↑


반대로

DF ↑
 ↓
IDF ↓
 ↓
TF-IDF 상대적 중요도 ↓


따라서,

현재 Document에서는 의미 있게 등장하면서
다른 Documents에서는 너무 흔하지 않은 Term이
현재 Document를 특징짓는 중요한 Term이 될 수 있다.
""")