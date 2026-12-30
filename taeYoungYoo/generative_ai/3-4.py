import numpy as np
from sentence_transformers import SentenceTransformer


# ----------------------------------------
# Step 1. 원본 문서
# ----------------------------------------

document = """
우리 회사는 유연근무제를 운영합니다.
출근 시간은 오전 9시부터 10시 사이이며, 하루 8시간 근무합니다.
재택근무는 부서장의 사전 승인을 받은 경우 사용할 수 있습니다.

연차는 입사 후 근속 기간과 회사 규정에 따라 부여됩니다.
연차 사용을 원하는 직원은 사전에 휴가 신청서를 제출해야 합니다.
긴급한 사유가 있는 경우 사후 승인을 받을 수 있습니다.

출장 신청은 출장 시작 전에 부서장의 승인을 받아야 합니다.
출장비에는 교통비, 숙박비, 식비가 포함됩니다.
숙박비는 지역별 한도 금액 내에서 지급합니다.
출장 종료 후 7일 이내에 증빙 서류를 제출해야 합니다.
"""


# ----------------------------------------
# Step 2. Chunking
# ----------------------------------------

def split_by_paragraph(text):

    paragraphs = text.strip().split("\n\n")

    return [
        p.strip()
        for p in paragraphs
        if p.strip()
    ]


chunks = split_by_paragraph(document)

print("[1] Chunk 개수:", len(chunks))


# ----------------------------------------
# Step 3. Embedding Model
# ----------------------------------------

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


# ----------------------------------------
# Step 4. Chunk Embedding
# ----------------------------------------

vectors = model.encode(chunks)

print("[2] Vector Shape:", vectors.shape)

assert len(chunks) == len(vectors)


# ----------------------------------------
# Step 5. Chunk와 Vector 연결
# ----------------------------------------

chunk_records = []

for i, (chunk, vector) in enumerate(
    zip(chunks, vectors)
):

    chunk_records.append({
        "chunk_id": i,
        "text": chunk,
        "vector": vector
    })


# ----------------------------------------
# Step 6. 연결 관계 확인
# ----------------------------------------

print("\n[3] Chunk와 Vector 연결")

for record in chunk_records:

    print("\nChunk ID:", record["chunk_id"])
    print("Text:", record["text"][:50])
    print("Vector Shape:", record["vector"].shape)


# ----------------------------------------
# Step 7. 사용자 질문
# ----------------------------------------

question = "출장비에는 어떤 항목이 포함되나요?"

question_vector = model.encode(question)

print("\n[4] Question:", question)


# ----------------------------------------
# Step 8. Cosine Similarity
# ----------------------------------------

def cosine_similarity(a, b):

    denominator = (
        np.linalg.norm(a) *
        np.linalg.norm(b)
    )

    if denominator == 0:
        return 0.0

    return float(np.dot(a, b) / denominator)


# ----------------------------------------
# Step 9. 유사도 계산
# ----------------------------------------

similarities = []

for record in chunk_records:

    score = cosine_similarity(
        question_vector,
        record["vector"]
    )

    similarities.append({
        "chunk_id": record["chunk_id"],
        "text": record["text"],
        "score": score
    })


# ----------------------------------------
# Step 10. 유사도 순위 정렬
# ----------------------------------------

ranked_results = sorted(
    similarities,
    key=lambda x: x["score"],
    reverse=True
)


# ----------------------------------------
# Step 11. Top-K 검색
# ----------------------------------------

top_k = 2
top_results = ranked_results[:top_k]

print("\n[5] Top-K 검색 결과")

for rank, result in enumerate(top_results, start=1):

    print(f"\nRank {rank}")
    print("Chunk ID:", result["chunk_id"])
    print("Similarity:", round(result["score"], 4))
    print("Text:", result["text"])


# ----------------------------------------
# Step 12. Context 구성
# ----------------------------------------

context = "\n\n".join(
    result["text"]
    for result in top_results
)

print("\n[6] 검색된 Context")
print(context)


# ----------------------------------------
# Step 13. 실습 완료
# ----------------------------------------

print("\nMini 실습 ④ 완료!")