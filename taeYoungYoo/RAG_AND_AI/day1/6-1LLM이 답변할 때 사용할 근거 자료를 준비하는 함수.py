# RAG Day 1 - Part 6
# Retrieved Chunks -> Context
# 1. 검색된 Chunk 예제
retrieved_chunks = [
    "휴가 신청은 사내 인사 시스템에서 진행합니다.",
    "휴가 신청 후 팀장의 승인이 필요합니다.",
    "승인이 완료되면 인사팀에서 최종 처리합니다."
]

def build_context(chunks, top_k=3):
    selected_chunks = chunks[:top_k]

    context_parts = []

    for i, chunk in enumerate(selected_chunks, 1):
        context_parts.append(f"[문서 {i}]\n {chunk}")

    context = "\n\n".join(context_parts)

    return context


# Top-K 변경 실행
if __name__=='__main__':
    print("==== Top-K = 1 ====")
    print(build_context(retrieved_chunks, 1))

    print("==== Top-K = 2 ====")
    print(build_context(retrieved_chunks, 2))

    print("==== Top-K = 3 ====")
    print(build_context(retrieved_chunks, 3))

    # 최종 Context 생성
    final_context = build_context(
        retrieved_chunks, 
        top_k=3
    )

    print('==== 최종 Context ====')
    print(final_context)

    print("Context 생성 완료")