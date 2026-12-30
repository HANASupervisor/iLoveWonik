# ============================================
# RAG Day 1 - Part 6
# Mini 실습 ④ — Context를 바꿔보자
# ============================================

import requests


# --------------------------------------------
# 1. 동일한 사용자 질문
# --------------------------------------------

question = "국내 출장비는 얼마인가요?"


# --------------------------------------------
# 2. Context A - 답이 있는 문서
# --------------------------------------------

retrieved_chunks_a = [
    "국내 출장비는 1일 5만원입니다.",
    "숙박비는 별도로 실비 처리합니다."
]


# --------------------------------------------
# 3. Context B - 답이 없는 문서
# --------------------------------------------

retrieved_chunks_b = [
    "연차휴가는 연간 15일입니다.",
    "보안교육은 연 1회 실시합니다."
]


# --------------------------------------------
# 4. Context Builder
# --------------------------------------------

def build_context(chunks):

    context_parts = []

    for i, chunk in enumerate(chunks, 1):

        context_parts.append(
            f"[문서 {i}]\n{chunk}"
        )

    return "\n\n".join(context_parts)


# --------------------------------------------
# 5. RAG Prompt Builder
# --------------------------------------------

def build_prompt(question, context):

    return f"""
당신은 회사 내부 문서에 근거하여
답변하는 AI 어시스턴트입니다.

[답변 규칙]

1. 제공된 Context의 정보만 사용하세요.

2. Context에 없는 내용은 추측하지 마세요.

3. Context에서 질문의 답을 찾을 수 없다면
   반드시 다음 문장으로 답하세요.

   "제공된 문서에서 확인할 수 없습니다."

4. 답변은 정확하고 간결하게 작성하세요.

[Context]
{context}

[Question]
{question}

[Answer]
"""


# --------------------------------------------
# 6. Ollama 호출 함수
# --------------------------------------------

def call_llm(prompt):

    url = "http://localhost:11434/api/generate"

    payload = {
        "model": "gemma3:1b",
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

    return response.json()["response"]


# --------------------------------------------
# 7. 테스트 함수
# --------------------------------------------

def test_context(name, question, chunks):

    print("\n" + "=" * 55)
    print(name)
    print("=" * 55)

    # Context 생성
    context = build_context(chunks)

    print("\n[Context]")
    print(context)

    # Prompt 생성
    prompt = build_prompt(question, context)

    print("\n[Question]")
    print(question)

    # LLM 실행
    answer = call_llm(prompt)

    print("\n[LLM Answer]")
    print(answer)

    return answer


# --------------------------------------------
# 8. 메인 프로그램
# --------------------------------------------

if __name__ == "__main__":

    print("===== Mini 실습 ④ 시작 =====")

    # Context A 테스트
    answer_a = test_context(
        "Context A - 출장비 규정",
        question,
        retrieved_chunks_a
    )

    # Context B 테스트
    answer_b = test_context(
        "Context B - 관련 없는 규정",
        question,
        retrieved_chunks_b
    )

    # 결과 비교
    print("\n" + "=" * 55)
    print("===== Context A/B 결과 비교 =====")
    print("=" * 55)

    print("\nContext A 답변:")
    print(answer_a)

    print("\nContext B 답변:")
    print(answer_b)

    print("\n===== 실습 완료 =====")