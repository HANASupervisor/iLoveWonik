"""기존 Python 조건문 기반 Agent."""
from tools import calculator, classify, document_search, general_answer


def run_agent(question: str) -> dict[str, str]:
    tool = classify(question)
    if tool == "document":
        answer = document_search(question)
    elif tool == "calculator":
        answer = calculator(question)
    else:
        answer = general_answer(question)
    return {"question": question, "route": tool, "answer": answer}


if __name__ == "__main__":
    for question in ("회사 휴가 규정을 알려줘", "12와 23을 더해 계산해 줘", "안녕하세요"):
        print(run_agent(question))
