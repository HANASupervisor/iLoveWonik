# ============================================
# RAG Day 1 - Part 6
# Mini 실습 ③ — 답이 없을 때 규칙 추가
# ============================================

import requests


# --------------------------------------------
# 1. Retrieved Chunks
# --------------------------------------------

retrieved_chunks = [
    "휴가 신청은 사내 인사 시스템에서 진행합니다.",
    "휴가 신청 후 팀장의 승인이 필요합니다.",
    "승인이 완료되면 인사팀에서 최종 처리합니다."
]


# --------------------------------------------
# 2. Context Builder
# --------------------------------------------

def build_context(chunks, top_k=3):

    selected_chunks = chunks[:top_k]

    context_parts = []

    for i, chunk in enumerate(selected_chunks, 1):
        context_parts.append(
            f"[문서 {i}]\n{chunk}"
        )

    return "\n\n".join(context_parts)


# --------------------------------------------
# 3. Prompt v1
# --------------------------------------------

def build_prompt_v1(question, context):

    return f"""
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


# --------------------------------------------
# 4. Prompt v2
# --------------------------------------------

def build_prompt_v2(question, context):

    return f"""
당신은 회사 내부 문서에 근거하여
답변하는 AI 어시스턴트입니다.

[답변 규칙]

1. 제공된 Context에 있는 정보만 사용하세요.

2. Context에 없는 내용은 추측하지 마세요.

3. 질문에 대한 답을 Context에서 찾을 수 없다면
   반드시 다음 문장을 출력하세요.

   "제공된 문서에서 답을 찾을 수 없습니다."

4. Context에 있는 내용은 정확하고 간결하게
   정리하여 답변하세요.

[Context]
{context}

[Question]
{question}

[Answer]
"""


# --------------------------------------------
# 5. Ollama LLM 호출
# --------------------------------------------

def call_llm(prompt):

    url = "http://localhost:11434/api/generate"

    payload = {
        "model": "gemma3:4b",
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0
        }
    }

    response = requests.post(
        url,
        json=payload,
        timeout=180
    )

    response.raise_for_status()

    result = response.json()

    return result["response"]


# --------------------------------------------
# 6. 테스트 함수
# --------------------------------------------

def test_question(question, context):

    print("\n" + "=" * 50)
    print("질문:", question)
    print("=" * 50)

    prompt_v1 = build_prompt_v1(
        question,
        context
    )

    prompt_v2 = build_prompt_v2(
        question,
        context
    )

    answer_v1 = call_llm(prompt_v1)
    answer_v2 = call_llm(prompt_v2)

    print("\n[Prompt v1 답변]")
    print(answer_v1)

    print("\n[Prompt v2 답변]")
    print(answer_v2)


# --------------------------------------------
# 7. 메인 프로그램
# --------------------------------------------

if __name__ == "__main__":

    # Context 생성
    context = build_context(
        retrieved_chunks,
        top_k=3
    )

    print("===== 생성된 Context =====")
    print(context)

    # 테스트 1: 답이 있는 질문
    question1 = "휴가 신청 절차는 어떻게 되나요?"

    test_question(
        question1,
        context
    )

    # 테스트 2: 답이 없는 질문
    question2 = "우리 회사의 해외 지사는 어디에 있나요?"

    test_question(
        question2,
        context
    )

    print("\n===== 실습 완료 =====")
