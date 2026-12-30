import ollama

# Context 후보
contexts = {
    "A": """
    ABC사의 본사는 서울에 있습니다.
    """,

    "B": """
    ABC사는 직원에게
    연간 15일의 연차휴가를 제공합니다.
    """,

    "C": """
    ABC사의 미사용 연차는
    다음 해로 이월되지 않습니다.
    """,

    "D": """
    ABC사는 AI 서비스를 개발하고 있습니다.
    """
}

# Question
question = """
ABC사의 미사용 연차는
다음 해로 이월되나요?
"""

# Relevant context 선택
context = contexts['C']

# Prompt 생성
prompt = f"""
다음 Context에 포함된 정보만 사용하여
질문에 답하세요.

Context에 답이 없다면
"제공된 정보에서 확인할 수 없습니다."
라고 답하세요.

[Context]
{context}

[Question]
{question}

[Answer]
"""

# Ollama 호출
response = ollama.chat(
    model='llama3.2',
    messages=[
        {
            'role': 'user',
            'content': prompt
        }
    ]
)

# 결과 확인
answer = response['message']['content']

print('Question:')
print(question)

print("Selected Context:")
print(context)

print('Answer:')
print(answer)

