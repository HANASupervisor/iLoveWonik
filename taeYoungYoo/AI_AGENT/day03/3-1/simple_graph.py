"""Mini 실습 ①: 세 개의 Node를 Edge로 연결하는 Simple Graph."""
from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class AgentState(TypedDict):
    question: str
    context: str
    answer: str


def input_node(state: AgentState) -> dict:
    print('[1] 질문 입력')
    print(f'    질문: {state["question"]}')
    return {}


def process_node(state: AgentState) -> dict:
    print('[2] 질문 처리')
    context = f'분석된 질문: {state["question"]}'
    return {'context': context}


def answer_node(state: AgentState) -> dict:
    print('[3] 답변 생성')
    return {'answer': f'{state["context"]} / 처리 완료'}


def build_graph():
    builder = StateGraph(AgentState)
    builder.add_node('input', input_node)
    builder.add_node('process', process_node)
    builder.add_node('answer', answer_node)
    builder.add_edge(START, 'input')
    builder.add_edge('input', 'process')
    builder.add_edge('process', 'answer')
    builder.add_edge('answer', END)
    return builder.compile()


def main():
    app = build_graph()
    initial_state: AgentState = {
        'question': '회사의 휴가 규정은?',
        'context': '',
        'answer': '',
    }
    result = app.invoke(initial_state)
    print('\n최종 결과:', result['answer'])
    print('최종 State:', result)


if __name__ == '__main__':
    main()
