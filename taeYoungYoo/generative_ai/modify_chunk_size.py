text = (
    "회사의 휴가 신청은 인사시스템에서 진행합니다. "
    "휴가 신청 시에는 승인 절차와 함께 관련 서류를 "
    "제출해야 합니다. 연차 사용은 연간 15일을 "
    "기준으로 하며, 부득이한 경우 추가 신청이 가능합니다."
)

# step 2. chunking 함수
def chunk_text(text, chunk_size=50):
    if chunk_size <= 0:
        raise ValueError("chunk_size는 0보다 커야합니다.")

    chunks = []

    for i in range(0, len(text), chunk_size):
        chunk = text[i: i + chunk_size]
        chunks.append(chunk)

    return chunks


# step 3. chunk size 설정
sizes = [50, 100, 200]

print("=== Original Document ===")
print(text)
print(len(text))


# step 4. Chunk size별 실행
results = []

for size in sizes:
    chunks = chunk_text(text, chunk_size=size)

    print(size)
    print(len(chunks))

    for i, chunk in enumerate(chunks, start=1):
        print(f'=== Chunk{i} ===')
        print(chunk)
        print(len(chunk))

    results.append({
        "chunk_size": size,
        "chunk_count": len(chunks),
        'lengths': [len(c) for c in chunks]
    })


# step 5. 결과 비교
print('=== Comparision ===')
for result in results:
    print(f"size={result['chunk_size']}")
    print(f"Count={result['chunk_count']}")
    print(f"Length={result}")


# step 6. 검증
print("=== Verification ===")
for size in sizes:
    chunks = chunk_text(text, size)
    restored = "".join(chunks)
    