from typing import TypedDict
from langgraph.graph import StateGraph, START, END

# 
class AgentState(TypedDict):
    question: str
    answer: str

def hello_node(state: AgentState) -> dict[str, str]:
    question = state['question']
    print('[Hello Node 실행 - 수정 버전]')
    print('입력 질문:', question)
    return {'answer': f"안녕하세요! '{question}' 질문을 받았습니다."}

def build_graph():
    builder = StateGraph(AgentState)
    builder.add_node('hello', hello_node)
    builder.add_edge(START, 'hello')
    builder.add_edge('hello', END)
    return builder.compile()

if __name__ == '__main__':
    result = build_graph().invoke({'question': 'LangGraph란?', 'answer': ''})
    print('\n[최종 State]')
    print(result)
