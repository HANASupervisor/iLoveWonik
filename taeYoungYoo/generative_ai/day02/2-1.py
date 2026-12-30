user_prompt = "제주도 2박 3일 여행 일정을 추천해 주세요."

import ollama

def ask_llama(system_prompt, user_prompt):
    response = ollama.chat(
        model="llama3.2",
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

system_a = """
당신은 여행 전문가입니다.
여행지를 추천할 때 관광지, 이동 경로, 맛집 등을
구체적이고 실용적으로 설명해 주세요.
"""

result_a = ask_llama(system_a, user_prompt)

print("=== 여행 전문가 ===")
print(result_a)

system_b = """
당신은 나와 친한 친구입니다.
친구에게 여행을 추천하듯 편하고 친근하게 이야기해 주세요.
"""

result_b = ask_llama(system_b, user_prompt)

print("=== 친한 친구 ===")
print(result_b)

system_c = """
당신은 여행 경험이 없는 초보자를 도와주는 여행 선생님입니다.
처음 여행하는 사람도 이해할 수 있도록
쉽고 단계적으로 설명해 주세요.
"""

result_c = ask_llama(system_c, user_prompt)

print("=== 초보자용 여행 선생님 ===")
print(result_c)

roles = [
    "당신은 여행 전문가입니다.",
    "당신은 친한 친구입니다.",
    "당신은 여행 선생님입니다.",
    "당신은 가성비 여행 전문가입니다."
]

for role in roles:
    print("=" * 50)
    print("System Prompt:", role)
    print("=" * 50)

    result = ask_llama(role, user_prompt)
    print(result)
    print()