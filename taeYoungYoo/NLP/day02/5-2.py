# Mini 실습
# 
# TF와 DF의 차이를 이해한다.
# TF는 하나의 Document안에서 Term의 등장 횟수를 센다
# DF는 Term이 등장한 Document의 개수를 센다.
# 같은 Term이라도 TF와 DF의 의미가 다름을 확인한다. 


# 1. Documents 준비
documents = [
    'AI AI NLP',
    'AI Python',
    'NLP Python'
]

print('1. Documents')
for i, document in enumerate(documents, start=1):
    print(f"D{i}: {document}")


# 2. Tokenization
tokenized_documents = []

for document in documents:
    tokens = document.split()
    tokenized_documents.append(tokens)

print('2. Tokenized Documents')
for i, tokens in enumerate(tokenized_documents, start=1):
    print(f"D{i}: {tokens}")


# 3. Vocabulary 만들기
vocabulary = set()

for tokens in tokenized_documents:
    vocabulary.update(tokens)

vocabulary = sorted(vocabulary)
print(vocabulary)

# 4. D1의 TF 계산
# 
# TF(Term Frequency)
# -> 하나의 Document 안에서
# 특정 Term이 몇번 등장하는가? 
d1 = tokenized_documents[0]
print(d1)
print()

for term in vocabulary:
    tf = d1.count(term)
    print(f"{term:10s} -> TF = {tf}")


# 5. 모든 Document의 TF 계산
print('5. 모든 Document의 TF')

tf_result = []

for i, tokens in enumerate(tokenized_documents, start=1):
    document_tf = {}
    print(f"\n[D{i}]")
    for term in vocabulary:
        tf = tokens.count(term)
        document_tf[term] = tf
        print(f"{term:10s} -> {tf}")

    tf_result.append(document_tf)

# 6. TF Table 출력
print('6. TF Table')
print(
    f"{'Term':10s}"
    f"{'D1':>8s}"
    f"{'D2':>8s}"
    f"{'D3':>8s}"
)

for term in vocabulary:
    print(
        f"{term:10s}"
        f"{tf_result[0][term]:>8}"
        f"{tf_result[1][term]:>8}"
        f"{tf_result[2][term]:>8}"
    )

# 7. DF 계산
# 
# DF(Document Frequency)
# -> 전체 Documents 중에서
#    특정 Term이 몇 개의 Document에 등장하는가

# 주의 
# 한 Document에서 여러 번 등장해도 
# DF에서는 해당 Document를 한 번만 센다.
df_result = {}

for term in vocabulary:
    df = 0
    for tokens in tokenized_documents:
        if term in tokens:
            df += 1
    df_result[term] = df

print('7. DF')

for term in vocabulary:
    print(f"{term:10s} -> DF = {df_result[term]}")

# 8. Document별 등장 여부
print('8. Document별 등장 여부')
print(
    f"{'Term':10s}"
    f"{'D1':>8s}"
    f"{'D2':>8s}"
    f"{'D3':>8s}"
    f"{'DF':>8s}"
)

for term in vocabulary:

    exists = []

    for tokens in tokenized_documents:

        if term in tokens:
            exists.append("O")
        else:
            exists.append("X")

    print(
        f"{term:10s}"
        f"{exists[0]:>8s}"
        f"{exists[1]:>8s}"
        f"{exists[2]:>8s}"
        f"{df_result[term]:>8}"
    )

# 9. D1의 TF와 전체 DF 비교
print("9. D1의 TF vs 전체 DF")
print(
    f"{'Term':10s}"
    f"{'TF(D1)':>12s}"
    f"{'DF':>10s}"
)

for term in vocabulary:

    tf_d1 = tf_result[0][term]
    df = df_result[term]

    print(
        f"{term:10s}"
        f"{tf_d1:>12}"
        f"{df:>10}"
    )

# # 10. AI를 이용해서 TF와 DF 차이 확인
# print("\n" + "=" * 60)
# print("10. AI의 TF와 DF")
# print("=" * 60)

# print("D1: AI AI NLP")
# print("D2: AI Python")
# print("D3: NLP Python")

# print()

# print("D1 안에서 AI 등장 횟수")
# print("→ TF(D1, AI) =", tf_result[0]["AI"])

# print()

# print("AI가 등장한 Document")
# print("D1 → O")
# print("D2 → O")
# print("D3 → X")

# print()

# print("→ DF(AI) =", df_result["AI"])

# 11. 핵심 차이 출력
print("\n" + "=" * 60)
print("11. TF와 DF의 핵심 차이")
print("=" * 60)

print("""
TF (Term Frequency)
→ 하나의 Document 안에서
→ 특정 Term이 몇 번 등장하는가?

DF (Document Frequency)
→ 전체 Documents 중에서
→ 특정 Term이 몇 개의 Document에 등장하는가?

핵심:
TF = 문서 안을 본다.
DF = 문서들을 본다.
""")

# 12. 가장 중요한 오해 확인
print("12. 한 Document에서 여러 번 등장하면?")
test_documents = [
    "AI AI AI AI AI",
    "AI",
    "NLP"
]

print("D1: AI AI AI AI AI")
print("D2: AI")
print("D3: NLP")

print()

test_tokens = []

for document in test_documents:
    test_tokens.append(document.split())


# D1에서 AI의 TF
ai_tf_d1 = test_tokens[0].count("AI")


# AI의 DF
ai_df = 0

for tokens in test_tokens:

    if "AI" in tokens:
        ai_df += 1


print("D1에서 AI 등장 횟수")
print(f"TF(D1, AI) = {ai_tf_d1}")

print()

print("AI가 등장한 Document")
print("D1 → O")
print("D2 → O")
print("D3 → X")

print()

print(f"DF(AI) = {ai_df}")


# ------------------------------------------------------------
# 13. 최종 정리
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("13. Mini 실습 핵심")
print("=" * 60)

print("""
D1: AI AI AI AI AI
D2: AI
D3: NLP

AI는 D1에서 5번 등장한다.
→ TF(D1, AI) = 5

하지만 AI가 등장한 Document는
D1과 D2 두 개이다.
→ DF(AI) = 2

따라서

TF
→ 한 Document 안에서 등장 횟수

DF
→ Term이 등장한 Document 수

한 Document에서 같은 Term이 여러 번 등장해도
DF에서는 그 Document를 한 번만 센다.
""")
