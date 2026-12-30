from ollama import chat

# 1. Context 준비
context = """
제10조 국내 출장

국내 출장의 경우
출장비로 1일 5만원을 지급한다.

숙박비는 별도로 실비 처리한다.
"""

# 2. 사용자 질문
question = "국내 출장비는 얼마인가요?"

# 3. Prompt 구성
prompt = f"""
당신은 회사 내부 규정 안내 AI입니다.

다음 규칙을 지켜 답변하세요.

1. 반드시 제공된 Context를 참고하세요.
2. Context에 있는 내용만 근거로 답변하세요.
3. Context에 없는 내용은 추측하지 마세요.
4. 답변을 간결하게 작성하세요.
5. 답을 찾을 수 없다면
   "문서에서 확인할 수 없습니다."라고 답변하세요.

[Context]
{context}

[Question]
{question}
"""

# 4. Ollama 호출
response = chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ],
    options={
        "temperature": 0
    }
)

# 5. 답변 추출
answer = response["message"]["content"]

# 6. 결과 출력
print("Question:")
print(question)

print("\nContext:")
print(context)

print("\nLLM Answer:")
print(answer)