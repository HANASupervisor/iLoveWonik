# step 1. 예제 문서 준비
text = (
    "회사의 휴가 신청은 인사시스템에서 진행합니다."
    "휴가 신청 시에는 승인 절차와 함께 관련 서류를"
    "제출해야 합니다. 연차 사용은 연간 15일을 "
    "기준으로 하며, 부득이한 경우 추가 신청이 가능합니다."
)

# step 2. Chunk size 설정
chunk_size = 50

# step 3. chunking 함수
def chunk_text(text, chunk_size=50):
    if chunk_size <= 0:
        raise ValueError("chunk_size는 0보다 커야합니다.")

    chunks = []

    for i in range(0, len(text), chunk_size):
        chunk = text[i: i + chunk_size]
        chunks.append(chunk)

    return chunks


# step 4. chunking 실행
chunks = chunk_text(text, chunk_size) 

# step5. 원본 문서 확인
print("=== Original Document ===")
print(text)
print("len(text)", len(text))

# step6. Chunk 개수 확인
print("=== Chunking Result ===")
print(chunk_size)
print(len(chunks))


# step7. 각 chunk 내용 및 길이 확인
for i, chunk in enumerate(chunks, start=1):
    print(f"=== Chunk {i}  ===")
    print(chunk)
    print(len(chunk))


# step8. 전체 문자 수 검증
total_length = sum(len(chunk) for chunk in chunks)

print("\n=== Verification ===")
print("Original Length:", len(text))
print("Total Chunk Length:", total_length)
print("Same Length:", len(text) == total_length)
print("Same Content:", "".join(chunks) == text)