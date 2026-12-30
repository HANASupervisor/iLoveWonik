import ollama

# Documents
documents = [
    """
    [연차 규정]
    ABC사의 연차휴가는 연간 15일입니다.
    미사용 연차는 다음 해로 이월되지 않습니다.
    연차 신청은 최소 3일 전에 인사팀에 요청해야 합니다.
    """,

    """
    [출장 규정]
    국내 출장비는 1일 5만원입니다.
    출장 신청은 최소 3일 전에 해야 합니다.
    해외 출장비는 별도의 출장 규정을 따릅니다.
    """,

    """
    [교육비 규정]
    직원 교육비는 연간 최대 100만원까지 지원합니다.
    교육비 지원을 받으려면 사전에 팀장의 승인을 받아야 합니다.
    """,

    """
    [근무시간 규정]
    기본 근무시간은 오전 9시부터 오후 6시까지입니다.
    """
]

# System Prompt
system_prompt = """
당신은 ABC사의 사내 규정에 답변하는 AI 비서입니다.

규칙:
1. 제공된 Context에 있는 정보만 사용하세요.
2. Context에 없는 내용은 추측하지 마세요.
3. Question과 관련된 정보를 근거로 답하세요.
4. Context에 답이 없다면
   "제공된 정보에서 확인할 수 없습니다."
   라고 답하세요.
"""

# Context 선택
def select_context(question):
    if '연차' in question:
        return documents[0]
    elif '출장' in question:
        return documents[1]
    elif '교육비' in question:
        return documents[2]
    elif '근무시간' in question:
        return documents[3]
    else:
        return ""


# Context Q & A
def ask_context(context, question):

    prompt = f"""
    [Context]
    {context}

    [Question]
    {question}

    [Answer]
    """

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


# 5. Q&A Pipeline
def ask(question):

    context = select_context(question)

    if not context:
        return "관련 Context를 찾을 수 없습니다."

    return ask_context(
        context,
        question
    )

# 6. Question
questions = [
    "연차휴가는 몇 일인가요?",
    "미사용 연차는 이월되나요?",
    "국내 출장비는 얼마인가요?",
    "출장 신청은 언제 해야 하나요?",
    "교육비는 최대 얼마까지 지원되나요?",
    "교육비를 받으려면 누구의 승인이 필요한가요?",
    "기본 근무시간은 몇 시부터 몇 시까지인가요?",
    "재택근무는 가능한가요?"
]


for question in questions:

    answer = ask(question)

    print("=" * 60)
    print("Question:")
    print(question)

    print("\nAnswer:")
    print(answer)