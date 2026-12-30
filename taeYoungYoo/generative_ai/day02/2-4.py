import ollama

model_name = "llama3.2"

user_prompt = """
LLM이 무엇인지 설명해 주세요.
"""

system_prompt = """
당신은 AI 입문 교육 강사입니다.
AI를 처음 배우는 학생도 이해할 수 있도록
쉽고 친절하게 설명하세요.
"""

response = ollama.chat(
    model=model_name,
    messages=[
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": user_prompt
        }
    ]
)

print(response["message"]["content"])

{"role": "system", "content": system_prompt}
{"role": "user", "content": user_prompt}

system_prompt = """
당신은 머신러닝 엔지니어입니다.
기술 용어를 정확하게 사용하여
전문적이고 기술적으로 설명하세요.
"""

response = ollama.chat(
    model=model_name,
    messages=[
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": user_prompt
        }
    ]
)

print(response["message"]["content"])

system_prompt = """
당신은 기술 블로그 작성자입니다.
일반 독자가 흥미롭게 읽을 수 있도록
쉬운 예제와 비유를 사용하여 설명하세요.
"""

response = ollama.chat(
    model=model_name,
    messages=[
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": user_prompt
        }
    ]
)

print(response["message"]["content"])

response = ollama.chat(
    model=model_name,
    messages=[
        {
            "role": "system",
            "content": "당신은 AI 입문 강사입니다."
        },
        {
            "role": "user",
            "content": "LLM이 무엇인지 설명해 주세요."
        }
    ]
)

system_prompt = "..."
user_prompt = "..."

def ask_llama(system_prompt, user_prompt):
    response = ollama.chat(
        model=model_name,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ]
    )

    return response["message"]["content"]

system_prompt = """
당신은 AI 입문 교육 강사입니다.
초보자가 이해할 수 있도록 쉽게 설명하세요.
"""

user_prompt = "LLM이 무엇인지 설명해 주세요."

result = ask_llama(system_prompt, user_prompt)

print(result)
