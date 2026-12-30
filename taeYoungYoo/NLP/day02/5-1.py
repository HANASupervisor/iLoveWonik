documents = [
    'AI 기술 데이터',
    'Cloud 기술 서버',
    'NLP 기술 데이터'
]

print('1. Documents')
for i, document in enumerate(documents, start=1):
    print(f"D{i}: {document}")


# 2. 각 Document를 Term으로 분리
tokenized_documents = []

for document in documents:
    tokens = document.split()
    tokenized_documents.append(tokens)

print("2. Tokenized Documents")
for i, tokens in enumerate(tokenized_documents, start=1):
    print(f"D{i}: {tokens}")


# 3. Vocabulary 만들기
vocabulary = set()

for tokens in tokenized_documents:
    vocabulary.update(tokens)

vocabulary = sorted(vocabulary)

print('3. Vocabulary')
print(vocabulary)


# 4. 각 Term의 DF 계산
# DF(Document Frequency)
df_result = {}
for term in vocabulary:
    df = 0
    for tokens in tokenized_documents:
        # 현재 Document에 term이 존재하면
        # DF를 1 증가
        if term in tokens:
            df += 1

    df_result[term] = df

print('4. Document Frequency (DF)')
for term, df in df_result.items():
    print(f"{term:10s} -> DF = {df}")


# 5. Document 별 등장 여부 확인
print("5. Term이 어떤 Document에 등장하는가 ") 
for term in vocabulary:

    print(f"\n[{term}]")

    for i, tokens in enumerate(tokenized_documents, start=1):

        if term in tokens:
            print(f"D{i} → O")
        else:
            print(f"D{i} → X")


# ------------------------------------------------------------
# 6. DF가 높은 Term / 낮은 Term 구분
# ------------------------------------------------------------

num_documents = len(documents)

common_terms = []
rare_terms = []

for term, df in df_result.items():

    # 모든 Document에 등장
    if df == num_documents:
        common_terms.append(term)

    # 하나의 Document에만 등장
    if df == 1:
        rare_terms.append(term)


print("\n" + "=" * 60)
print("6. 공통 Term vs 특정 Document Term")
print("=" * 60)

print("공통 Term (DF 높음)")
print(common_terms)

print("\n특정 Document Term (DF 낮음)")
print(rare_terms)


# ------------------------------------------------------------
# 7. DF → IDF 방향 판단
#
# DF 높음 → IDF 낮아지는 방향
# DF 낮음 → IDF 높아지는 방향
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("7. DF → IDF 방향 판단")
print("=" * 60)

for term, df in df_result.items():

    if df == num_documents:

        print(
            f"{term:10s}"
            f" DF={df}"
            f" → 여러 Document에서 흔함"
            f" → IDF 낮아지는 방향"
        )

    elif df == 1:

        print(
            f"{term:10s}"
            f" DF={df}"
            f" → 특정 Document에만 등장"
            f" → IDF 높아지는 방향"
        )

    else:

        print(
            f"{term:10s}"
            f" DF={df}"
            f" → 일부 Document에 등장"
            f" → 중간 정도"
        )


# ------------------------------------------------------------
# 8. Document별 특징적인 Term 찾기
#
# 여기서는 단순화를 위해
# DF == 1인 Term을 특징적인 Term으로 판단
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("8. Document별 특징적인 Term")
print("=" * 60)

for i, tokens in enumerate(tokenized_documents, start=1):

    important_terms = []

    for term in tokens:

        if df_result[term] == 1:
            important_terms.append(term)

    print(f"D{i}: {documents[i - 1]}")
    print(f"특징적인 Term → {important_terms}")
    print()


# ------------------------------------------------------------
# 9. 기술 vs AI 비교
# ------------------------------------------------------------

print("=" * 60)
print("9. '기술' vs 'AI'")
print("=" * 60)

print(f"기술 → DF = {df_result['기술']}")
print(f"AI   → DF = {df_result['AI']}")

print()

if df_result["기술"] > df_result["AI"]:

    print("기술")
    print(" → DF 높음")
    print(" → 여러 Document에서 흔함")
    print(" → IDF 낮아지는 방향")
    print()

    print("AI")
    print(" → DF 낮음")
    print(" → 특정 Document에만 등장")
    print(" → IDF 높아지는 방향")


# ------------------------------------------------------------
# 10. 최종 정리
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("10. Mini 실습 핵심")
print("=" * 60)

print("""
DF 높음
    ↓
여러 Document에 등장
    ↓
흔한 Term
    ↓
IDF 낮아지는 방향


DF 낮음
    ↓
특정 Document에 등장
    ↓
희소한 Term
    ↓
IDF 높아지는 방향


따라서,

모든 문서에 등장하는 단어보다
특정 문서에만 등장하는 단어가
그 문서를 구분하는 데 더 특징적일 수 있다.
""")