"""두 방식이 같은 경로와 답변을 내는지 확인."""
from python_agent import run_agent as run_python
from langgraph_agent import run_agent as run_graph

QUESTIONS = [
    "회사 휴가 규정을 알려줘",
    "12와 23을 더해 계산해 줘",
    "안녕하세요",
    "회사 재택근무 규정을 알려줘",
    "20 + 5 계산",
]


def main() -> None:
    for question in QUESTIONS:
        old = run_python(question)
        new = run_graph(question)
        same = old == new
        print(f"질문: {question}")
        print(f"경로: {new['route']}")
        print(f"답변: {new['answer']}")
        print(f"결과 동일: {'PASS' if same else 'FAIL'}\n")
        assert same, f"결과 불일치: {question}"
    print("전체 테스트 통과")


if __name__ == "__main__":
    main()
