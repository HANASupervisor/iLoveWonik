# ============================================
# RAG Day 1 - Part 6
# Mini 실습 ⑥ — Context Builder 함수화
# ============================================


# --------------------------------------------
# 1. Context Builder
# --------------------------------------------

def build_context(chunks, top_k=3):

    # Top-K 값 검증
    if not isinstance(top_k, int) or isinstance(top_k, bool):
        raise TypeError("top_k는 정수여야 합니다.")

    if top_k < 1:
        raise ValueError("top_k는 1 이상이어야 합니다.")

    # 유효한 Chunk만 선택
    valid_chunks = [
        chunk.strip()
        for chunk in chunks
        if isinstance(chunk, str) and chunk.strip()
    ]

    # Top-K 적용
    selected_chunks = valid_chunks[:top_k]

    # 검색 결과가 없는 경우
    if not selected_chunks:
        return ""

    # 문서 번호 추가
    context_parts = [
        f"[문서 {i}]\n{chunk}"
        for i, chunk in enumerate(selected_chunks, 1)
    ]

    # Context 결합
    context = "\n\n".join(context_parts)

    return context


# --------------------------------------------
# 2. 테스트 데이터
# --------------------------------------------

retrieved_chunks = [
    "휴가 신청은 사내 인사 시스템에서 진행합니다.",
    "",
    "휴가 신청 후 팀장의 승인이 필요합니다.",
    "   ",
    "승인이 완료되면 인사팀에서 최종 처리합니다.",
    "연차휴가는 연간 15일입니다."
]


# --------------------------------------------
# 3. 테스트 함수
# --------------------------------------------

def test_context(name, chunks, top_k):

    print("\n" + "=" * 50)
    print(name)
    print("=" * 50)

    print("Top-K:", top_k)

    context = build_context(
        chunks,
        top_k=top_k
    )

    if context:
        print("\n[Context]")
        print(context)
    else:
        print("\n검색된 문서가 없습니다.")

    return context


# --------------------------------------------
# 4. 메인 프로그램
# --------------------------------------------

if __name__ == "__main__":

    print("===== Context Builder 실습 시작 =====")

    # 테스트 1: Top-K = 1
    test_context(
        "Test 1 - Top-K = 1",
        retrieved_chunks,
        1
    )

    # 테스트 2: Top-K = 2
    test_context(
        "Test 2 - Top-K = 2",
        retrieved_chunks,
        2
    )

    # 테스트 3: Top-K = 3
    test_context(
        "Test 3 - Top-K = 3",
        retrieved_chunks,
        3
    )

    # 테스트 4: 빈 검색 결과
    test_context(
        "Test 4 - Empty Chunks",
        [],
        3
    )

    # 테스트 5: 공백만 있는 Chunk
    test_context(
        "Test 5 - Blank Chunks",
        ["", "   ", "\n"],
        3
    )

    # 테스트 6: 잘못된 Top-K
    print("\n===== Test 6 - Invalid Top-K =====")

    try:
        build_context(
            retrieved_chunks,
            top_k=-1
        )

    except ValueError as e:
        print("오류 처리 확인:", e)

    print("\n===== Context Builder 실습 완료 =====")