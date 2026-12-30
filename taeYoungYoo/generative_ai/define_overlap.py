# mini03_overlap.py
# Mini 실습 ③ — Overlap 직접 구현

# -----------------------------------
# Step 1. 예제 문서
# -----------------------------------

text = (
    "회사의 휴가 신청은 인사시스템에서 진행합니다. "
    "휴가 신청 시에는 승인 절차와 함께 관련 서류를 "
    "제출해야 합니다. 연차 사용은 연간 15일을 "
    "기준으로 하며, 부득이한 경우 추가 신청이 가능합니다."
)


# -----------------------------------
# Step 2. Overlap Chunking 함수
# -----------------------------------

def chunk_text(text, chunk_size=50, overlap=20):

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

    for i in range(0, len(text), step):

        chunk = text[i:i + chunk_size]
        chunks.append(chunk)

        if i + chunk_size >= len(text):
            break

    return chunks


# -----------------------------------
# Step 3. 설정
# -----------------------------------

chunk_size = 50
overlap = 20

print("=== Original Document ===")
print(text)
print("Document Length:", len(text))

print("\n=== Settings ===")
print("Chunk Size:", chunk_size)
print("Overlap:", overlap)
print("Step:", chunk_size - overlap)


# -----------------------------------
# Step 4. Chunking 실행
# -----------------------------------

chunks = chunk_text(
    text,
    chunk_size=chunk_size,
    overlap=overlap
)

print("\n=== Chunking Result ===")
print("Chunk Count:", len(chunks))

for i, chunk in enumerate(chunks, 1):
    print(f"\n--- Chunk {i} ---")
    print(chunk)
    print("Length:", len(chunk))


# -----------------------------------
# Step 5. Overlap 검증
# -----------------------------------

print("\n=== Overlap Verification ===")

for i in range(len(chunks) - 1):

    left = chunks[i][-overlap:]
    right = chunks[i + 1][:overlap]

    print(f"\nChunk {i+1} -> Chunk {i+2}")
    print("Previous End:", repr(left))
    print("Next Start:", repr(right))
    print("Match:", left == right)


# -----------------------------------
# Step 6. Overlap 값 변경 실험
# -----------------------------------

print("\n=== Overlap Comparison ===")

for ov in [0, 10, 20]:

    result = chunk_text(
        text,
        chunk_size=50,
        overlap=ov
    )

    print(
        f"Overlap={ov}, "
        f"Step={50 - ov}, "
        f"Count={len(result)}, "
        f"Lengths={[len(c) for c in result]}"
    )