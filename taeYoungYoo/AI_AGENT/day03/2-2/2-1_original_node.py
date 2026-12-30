from typing import TypedDict
from langgraph.graph import StateGraph, START, END

# 그래프에서 공유할 State의 데이터 구조 정의
class AgentState(TypedDict):
    question: str
    answer: str

# 현재 State를 입력받아 변경할 State 값을 반환한다.
def hello_node(state: AgentState) -> dict[str, str]:
    question = state['question']
    print('[Hello Node 실행]')
    print('입력 질문:', question)
    return {'answer': f'입력한 질문: {question}'}

# 그래프 만드는함수
def build_graph():

    # AgentState를 사용하는 그래프 생성
    builder = StateGraph(AgentState)
    builder.add_node('hello', hello_node) # 노드 정의
    builder.add_edge(START, 'hello') # START -> hello 연결
    builder.add_edge('hello', END) # hello -> END 연결
    return builder.compile() # langgraph를 실행 가능한 객체로 컴파일해서 반환

if __name__ == '__main__':

    # 그래프를 생성하고 실행
    # invoke()에 전달한 값이 초기 State가 됨.
    result = build_graph().invoke({'question': 'AI Agent란?', 'answer': ''}) # AI Agent란? 이란 질문에 AI가 answer를 주면 그걸 반환(이 예제에서는 ollama연결 안되어있어서 반환값 없음)
    
    # 모든 노드 실행이 끝난 후 최종 State 출력
    print('\n[최종 State]')
    print(result)
