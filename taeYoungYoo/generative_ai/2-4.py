# mini04_overlap_compare.py
# Mini 실습 ④ — Overlap 비교

# -----------------------------------
# Step 1. 예제 Document
# -----------------------------------

text = (
    "생성형 AI는 새로운 콘텐츠를 생성합니다."
    "LLM은 Large Language Model입니다."
    "RAG는 검색과 생성을 결합합니다."
    "Embedding은 문장을 Vector로 변환합니다."
)


# -----------------------------------
# Step 2. Chunking 함수
# -----------------------------------

def chunk_text(text, chunk_size=50, overlap=0):

    if chunk_size <= 0:
        raise ValueError(
            "chunk_size는 0보다 커야 합니다."
        )

    if not 0 <= overlap < chunk_size:
        raise ValueError(
            "overlap은 0 이상 chunk_size 미만이어야 합니다."
        )

    chunks = []
    step = chunk_size - overlap

    for start in range(0, len(text), step):

        end = start + chunk_size
        chunk = text[start:end]

        chunks.append(chunk)

        if end >= len(text):
            break

    return chunks


# -----------------------------------
# Step 3. 실습 설정
# -----------------------------------

chunk_size = 50
overlap_values = [0, 10, 20]

print("=== Original Document ===")
print(text)
print("Document Length:", len(text))


# -----------------------------------
# Step 4. Overlap별 Chunking
# -----------------------------------

results = []

for overlap in overlap_values:

    chunks = chunk_text(
        text,
        chunk_size=chunk_size,
        overlap=overlap
    )

    step = chunk_size - overlap

    print("\n========================")
    print("Overlap:", overlap)
    print("Step:", step)
    print("Chunk Count:", len(chunks))
    print("========================")

    for i, chunk in enumerate(chunks, 1):
        print(f"\n--- Chunk {i} ---")
        print(chunk)
        print("Length:", len(chunk))

    # 전체 Chunk 문자 수
    total_length = sum(len(c) for c in chunks)

    # 중복으로 포함된 문자 수
    duplicate_length = total_length - len(text)

    # Overlap 검증
    overlap_valid = True

    if overlap > 0:
        for i in range(len(chunks) - 1):
            if chunks[i][-overlap:] != chunks[i + 1][:overlap]:
                overlap_valid = False

    results.append({
        "overlap": overlap,
        "step": step,
        "count": len(chunks),
        "total_length": total_length,
        "duplicate_length": duplicate_length,
        "valid": overlap_valid
    })


# -----------------------------------
# Step 5. 결과 비교
# -----------------------------------

print("\n=== Comparison ===")

for result in results:
    print(
        f"Overlap={result['overlap']}, "
        f"Step={result['step']}, "
        f"Count={result['count']}, "
        f"Total={result['total_length']}, "
        f"Duplicate={result['duplicate_length']}, "
        f"Valid={result['valid']}"
    )


# -----------------------------------
# Step 6. 결과 해석
# -----------------------------------

print("\n=== Conclusion ===")
print("Overlap이 증가하면 공유 문맥이 증가합니다.")
print("하지만 중복 데이터도 증가할 수 있습니다.")
print("문서 특성에 맞는 Overlap 설정이 필요합니다.")