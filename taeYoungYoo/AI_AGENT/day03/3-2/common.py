from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class AgentState(TypedDict):
    question: str
    context: str
    answer: str

def input_node(state: AgentState) -> dict:
    print('[1] 질문 입력')
    print('    질문:', state['question'])
    return {}

def process_node(state: AgentState) -> dict:
    print('[2] 질문 처리')
    return {'context': f"분석된 질문: {state['question']}"}

def answer_node(state: AgentState) -> dict:
    print('[3] 답변 생성')
    return {'answer': f"{state['context']} / 처리 완료"}

def initial_state():
    return {'question':'회사의 휴가 규정은?', 'context':'', 'answer':''}

def build_graph(changed=False):

    # 1. AgentState 구조를 사용하는 그래프 설계도 생성
    builder = StateGraph(AgentState)

    # 2. 그래프에서 실행할 함수 3개 등록
    # 첫 번째 인수: 노드 이름
    # 두 번째 인수: 실행할 Python 함수
    builder.add_node('input', input_node)
    builder.add_node('process', process_node)
    builder.add_node('answer', answer_node)

    # 3. changed 값에 따라서 실행 순서 결정
    sequence = (
        ['input', 'answer', 'process']
        if changed
        else ['input', 'process', 'answer']
    )

    # 4. START에서 첫 번째 노드로 연결
    builder.add_edge(START, sequence[0])

    # 5. 노드를 순서대로 연결
    for a, b in zip(sequence, sequence[1:]):
        builder.add_edge(a, b)

    # changed=True일 경우 input -> answer -> process -> END
    # changed=False일 경우 input -> process -> answer -> END
    # 6. 마지막 노드에서 END로 연결
    builder.add_edge(sequence[-1], END)

    # 7. 설계도가 아니라 실행가능한 그래프로 변환
    return builder.compile()



