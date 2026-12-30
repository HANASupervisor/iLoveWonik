user_prompt = "RAG가 무엇인지 설명해 주세요."

import ollama

def ask_llama(system_prompt, user_prompt):
    response = ollama.chat(
        model="qwen3.8",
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
당신은 AI 강사입니다.
초보자도 이해할 수 있도록
쉽고 친절한 말로 설명해 주세요.
"""

result_a = ask_llama(system_a, user_prompt)

print("=== Style A : 쉽고 친절하게 ===")
print(result_a)

system_b = """
당신은 AI 강사입니다.
전문적인 용어를 사용하여
정확하고 논리적으로 설명해 주세요.
"""

result_b = ask_llama(system_b, user_prompt)

print("=== Style B : 전문적이고 정확하게 ===")
print(result_b)

system_c = """
당신은 AI 강사입니다.
핵심 내용만 짧고 간결하게 설명해 주세요.
불필요하게 긴 설명은 피하세요.
"""

result_c = ask_llama(system_c, user_prompt)

print("=== Style C : 핵심만 간단하게 ===")
print(result_c)

styles = [
    "초보자도 이해할 수 있도록 쉽고 친절하게 설명해 주세요.",
    "전문적인 용어를 사용하여 정확하게 설명해 주세요.",
    "핵심 내용만 짧고 간결하게 설명해 주세요.",
    "일상생활의 비유를 사용하여 재미있게 설명해 주세요."
]

user_prompt = "RAG가 무엇인지 설명해 주세요."

for style in styles:

    system_prompt = f"""
    당신은 AI 강사입니다.
    {style}
    """

    print("=" * 60)
    print("Style:", style)
    print("=" * 60)

    result = ask_llama(system_prompt, user_prompt)
    print(result)
    print()