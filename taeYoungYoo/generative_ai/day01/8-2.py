import ollama

# 사용자 입력
user_input = input("You: ")

# 2. Prompt 구성
prompt = f"""
너는 친절한 AI 강사야.

다음 사용자 질문에 답변해줘.

조건:
- AI 초보자도 이해할 수 있게 설명
- 어려운 전문 용어는 쉽게 설명
- 필요한 경우 간단한 예제 포함

사용자 질문:
{user_input}
"""

# 3. Local LLM 호출
response = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)


# 4. Response 추출
answer = response["message"]["content"]


# 5. 결과 출력
print()
print("AI:", answer)