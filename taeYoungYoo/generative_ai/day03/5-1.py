import ollama

# Context 준비
context = """
ABC사의 연차휴가는 연간 15일입니다.
1년 이상 근속한 직원에게는 추가로 5일의 연차가 제공됩니다.
연차 신청은 최소 3일 전에 해야 합니다.
연차 신청은 인사팀에 요청해야 합니다.
"""

# question 준비
question = "1년9개월 근무한 신입인데 연차휴가는 몇 일인가요?"

# 3. Context Prompt 생성
prompt = f"""
다음 Context를 참고하여 질문에 답하세요.

[Context]
{context}

[Question]
{question}

[Answer]
"""

# 4. Ollama 호출
response = ollama.chat(
    model='qwen3.8',
    messages = [
        {
            'role': 'user',
            'content': prompt
        }
    ]
)

# 5. Answer 출력
answer = response['message']['content']

print(question)
print(answer)