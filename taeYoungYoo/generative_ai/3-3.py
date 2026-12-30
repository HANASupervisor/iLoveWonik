from sentence_transformers import SentenceTransformer

# ----------------------------------------
# Step 1. 원본 문서 준비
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

print("원본 문서 길이:", len(document.strip()))


# ----------------------------------------
# Step 2. 글자 수 기준 Chunk 함수
# ----------------------------------------

def split_by_size(text, chunk_size):

    text = text.strip()
    chunks = []

    for i in range(0, len(text), chunk_size):
        chunk = text[i:i + chunk_size]
        chunks.append(chunk)

    return chunks


# ----------------------------------------
# Step 3. 문단 기준 Chunk 함수
# ----------------------------------------

def split_by_paragraph(text):

    paragraphs = text.strip().split("\n\n")

    return [
        paragraph.strip()
        for paragraph in paragraphs
        if paragraph.strip()
    ]


# ----------------------------------------
# Step 4. 세 가지 Chunk 생성
# ----------------------------------------

small_chunks = split_by_size(document, 50)
large_chunks = split_by_size(document, 200)
paragraph_chunks = split_by_paragraph(document)

chunk_methods = {
    "Small (50자)": small_chunks,
    "Large (200자)": large_chunks,
    "Paragraph": paragraph_chunks
}


# ----------------------------------------
# Step 5. Chunk 개수 및 길이 확인
# ----------------------------------------

print("\n[1] Chunk 결과 비교")

for method, chunks in chunk_methods.items():

    print(f"\n{method}")
    print("Chunk 개수:", len(chunks))
    print("Chunk 길이:", [len(c) for c in chunks])


# ----------------------------------------
# Step 6. Embedding Model 로드
# ----------------------------------------

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

print("\nEmbedding Model 로드 완료")


# ----------------------------------------
# Step 7. 각 Chunk Embedding
# ----------------------------------------

embedding_results = {}

for method, chunks in chunk_methods.items():

    vectors = model.encode(chunks)

    embedding_results[method] = vectors


# ----------------------------------------
# Step 8. Vector Shape 비교
# ----------------------------------------

print("\n[2] Vector Shape 비교")

for method, vectors in embedding_results.items():

    print(f"\n{method}")
    print("Vector Shape:", vectors.shape)
    print("Vector 개수:", vectors.shape[0])
    print("Vector Dimension:", vectors.shape[1])


# ----------------------------------------
# Step 9. Vector 일부 값 비교
# ----------------------------------------

print("\n[3] 첫 번째 Vector 비교")

for method, vectors in embedding_results.items():

    print(f"\n{method}")
    print(vectors[0][:10])


# ----------------------------------------
# Step 10. 의미 단위 비교
# ----------------------------------------

keyword = "출장비"

print("\n[4] 의미 단위 비교")

for method, chunks in chunk_methods.items():

    print(f"\n{method}")

    for i, chunk in enumerate(chunks):

        if keyword in chunk:

            print(f"Chunk {i+1}")
            print(chunk)


# ----------------------------------------
# Step 11. 최종 결과
# ----------------------------------------

print("\n[5] 최종 결과")

for method, chunks in chunk_methods.items():

    vectors = embedding_results[method]

    print(
        f"{method}: "
        f"Chunk {len(chunks)}개, "
        f"Vector Shape {vectors.shape}"
    )

print("\nMini 실습 ③ 완료!")