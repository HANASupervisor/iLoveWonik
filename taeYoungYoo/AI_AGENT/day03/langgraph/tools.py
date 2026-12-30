"""교육용 모의 Tool. 외부 서비스 호출 없음."""

DOCUMENTS = {
    "휴가": "회사 휴가 규정: 연차 신청은 사내 시스템에서 진행합니다.",
    "재택": "회사 재택근무 규정: 사전 승인이 필요합니다.",
}


def document_search(question: str) -> str:
    for keyword, document in DOCUMENTS.items():
        if keyword in question:
            return document
    return "관련 문서를 찾지 못했습니다."


def calculator(question: str) -> str:
    # 교육용으로 명시적 숫자 두 개의 덧셈만 지원합니다.
    import re
    numbers = re.findall(r"\d+(?:\.\d+)?", question)
    if len(numbers) < 2:
        return "계산하려면 숫자 두 개를 입력해 주세요."
    a, b = map(float, numbers[:2])
    result = a + b
    value = int(result) if result.is_integer() else result
    return f"계산 결과: {value}"


def general_answer(question: str) -> str:
    return f"일반 답변(모의): '{question}'에 대한 안내입니다."


def classify(question: str) -> str:
    if any(word in question for word in ("휴가", "재택", "문서", "규정")):
        return "document"
    if any(word in question for word in ("계산", "더해", "합계", "+")):
        return "calculator"
    return "general"
