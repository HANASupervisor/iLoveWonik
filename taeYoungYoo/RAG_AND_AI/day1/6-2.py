# ============================================
# RAG Day 1 - Part 6
# Mini 실습 ② — RAG Prompt 만들기
#
# Retrieved Chunks
#       ↓
# build_context()
#       ↓
# Context
#       ↓
# build_prompt()
#       ↓
# Final RAG Prompt
# ============================================


# 1. Retrieved Chunks 준비
retrieved_chunks = [
    "휴가 신청은 사내 인사 시스템에서 진행합니다.",
    "휴가 신청 후 팀장의 승인이 필요합니다.",
    "승인이 완료되면 인사팀에서 최종 처리합니다."
]


# 2. Context Builder 함수
def build_context(chunks, top_k=3):

    selected_chunks = chunks[:top_k]

    context_parts = []

    for i, chunk in enumerate(selected_chunks, 1):

        context_parts.append(
            f"[문서 {i}]\n{chunk}"
        )

    context = "\n\n".join(context_parts)

    return context


# 3. RAG Prompt Builder 함수
def build_prompt(question, context):

    prompt = f"""
당신은 회사 내부 문서에 근거하여
답변하는 AI 어시스턴트입니다.

제공된 문서를 참고하여
사용자의 질문에 정확하고 간결하게 답변하세요.

[Context]
{context}

[Question]
{question}

[Answer]
"""

    return prompt


# 4. 메인 프로그램
if __name__ == "__main__":

    # Step 1. 사용자 질문
    question = (
        "우리 회사의 휴가 신청 절차는 "
        "어떻게 되나요?"
    )

    # Step 2. Context 생성
    context = build_context(
        retrieved_chunks,
        top_k=3
    )

    print("===== 생성된 Context =====")
    print(context)

    # Step 3. RAG Prompt 생성
    prompt = build_prompt(
        question,
        context
    )

    print("\n===== 생성된 RAG Prompt =====")
    print(prompt)

    # Step 4. 결과 확인
    print("===== 실행 결과 =====")
    print("Context 생성 완료")
    print("RAG Prompt 생성 완료")
    print("LLM 전달 준비 완료")
