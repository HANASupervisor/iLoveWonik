import ollama


# --------------------------------
# 1. Model
# --------------------------------

model_name = "llama3.2"


# --------------------------------
# 2. User Prompt
# --------------------------------

user_prompt = """
LLM이 무엇인지 설명해 주세요.
"""


# --------------------------------
# 3. System Prompts
# --------------------------------

system_a = """
당신은 AI를 처음 배우는 학생을 가르치는
친절한 AI 강사입니다.
쉽고 이해하기 쉬운 표현을 사용하세요.
"""

system_b = """
당신은 머신러닝 엔지니어입니다.
기술적이고 정확한 표현을 사용하세요.
"""

system_c = """
당신은 기술 블로그 작성자입니다.
흥미로운 예제와 쉬운 비유를 사용하세요.
"""


# --------------------------------
# 4. Ollama 호출 함수
# --------------------------------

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


# --------------------------------
# 5. System A
# --------------------------------

print("========== A. AI 입문 강사 ==========")

result_a = ask_llama(
    system_a,
    user_prompt
)

print(result_a)


# --------------------------------
# 6. System B
# --------------------------------

print("\n========== B. ML 엔지니어 ==========")

result_b = ask_llama(
    system_b,
    user_prompt
)

print(result_b)


# --------------------------------
# 7. System C
# --------------------------------

print("\n========== C. 기술 블로그 작성자 ==========")

result_c = ask_llama(
    system_c,
    user_prompt
)

print(result_c)