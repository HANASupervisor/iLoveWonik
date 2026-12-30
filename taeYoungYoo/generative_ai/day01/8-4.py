import ollama

user_input = input("질문: ")

prompt = f"""
{user_input}

조건:
- 표형태로 보여주세요
- 3가지로 정리해주세요
- 출처도 같이 포함해주세요
"""

response = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

print()
print("답변:")
print(response["message"]["content"])