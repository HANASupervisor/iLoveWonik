import ollama

# Context 준비
context = """
[ABC사 사내 규정]

1. 연차휴가
직원에게 연간 15일의 연차휴가를 제공합니다.
미사용 연차는 다음 해로 이월되지 않습니다.
연차 신청은 최소 3일 전에 인사팀에 요청해야 합니다.

2. 출장
국내 출장비는 1일 5만원입니다.
출장 신청은 최소 3일 전에 해야 합니다.

3. 교육비
직원 교육비는 연간 최대 100만원까지 지원합니다.
교육비 지원을 받으려면 사전에 팀장의 승인을 받아야 합니다.

4. 근무시간
기본 근무시간은 오전 9시부터 오후 6시까지입니다.
"""


# 2. Context Q&A 함수
def ask_context(context, question):
    prompt=f"""
    다음 Context에 포함된 정보만 사용하여
    질문에 답하세요.

    규칙:
    1. Question과 관련된 정보를 Context에서 찾아 답하세요.
    2. Context에 없는 내용은 추측하지 마세요.
    3. 답을 찾을 수 없다면
    "제공된 정보에서 확인할 수 없습니다."
    라고 답하세요.

    [Context]
    {context}

    [Question]
    {question}

    [Answer]
    """
    response = ollama.chat(
        model='llama3.2',
        messages=[
            {
                "role": 'user',
                "content": prompt
            }
        ]
    )

    return response['message']['content']


# 3. 여러 Question 준비
questions = [
    "연차휴가는 몇 일인가요?",
    "국내 출장비는 얼마인가요?",
    "직원 교육비는 최대 얼마까지 지원되나요?",
    "기본 근무시간은 몇 시부터 몇 시까지인가요?",
    "회사 식당의 점심시간은 몇 시인가요?"
]


# 4. Question 하나씩 테스트
question = questions[0]

answer = ask_context(
    context, 
    question
)

print(question)
print(f'\n{answer}')