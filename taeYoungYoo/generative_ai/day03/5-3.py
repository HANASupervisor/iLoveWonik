import ollama

# 1. Context
context = """
ABC사의 연차휴가는 연간 15일입니다.
1년 이상 근속한 직원에게는 추가로 5일의 연차가 제공됩니다.
연차 신청은 최소 3일 전에 해야 합니다.
연차 신청은 인사팀에 요청해야 합니다.
"""

# 2. Context에 답이 없는 Question
question = "회사 식당의 점심 메뉴는 무엇인가요?"


# -----------------------------------
# 3. Before - 제한 문구 없음
# -----------------------------------

prompt_before = f"""
다음 Context를 참고하여 질문에 답하세요.

[Context]
{context}

[Question]
{question}

[Answer]
"""

response_before = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": prompt_before
        }
    ]
)

answer_before = response_before["message"]["content"]


# -----------------------------------
# 4. After - 제한 문구 추가
# -----------------------------------

prompt_after = f"""
다음 Context를 사용하여 질문에 답하세요.

규칙:
1. 주어진 Context에 있는 내용만 사용하세요.
2. Context에 없는 내용은 추측하지 마세요.
3. Context에 답이 없다면
   "제공된 정보만으로는 알 수 없습니다."
   라고 답하세요.

[Context]
{context}

[Question]
{question}

[Answer]
"""

response_after = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": prompt_after
        }
    ]
)

answer_after = response_after["message"]["content"]


# -----------------------------------
# 5. 결과 비교
# -----------------------------------

print("===== Question =====")
print(question)

print("\n===== Before =====")
print(answer_before)

print("\n===== After =====")
print(answer_after)