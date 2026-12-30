from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class AgentState(TypedDict):
    question: str
    answer: str

def original_node(state: AgentState) -> dict[str, str]:
    return {'answer': f"입력한 질문: {state['question']}"}

def modified_node(state: AgentState) -> dict[str, str]:
    return {'answer': f"안녕하세요! '{state['question']}' 질문을 받았습니다."}

def build_graph(node_function):
    builder = StateGraph(AgentState)
    builder.add_node('hello', node_function)
    builder.add_edge(START, 'hello')
    builder.add_edge('hello', END)
    return builder.compile()

if __name__ == '__main__':
    question = 'LangGraph란?'
    initial_state = {'question': question, 'answer': ''}
    original_graph = build_graph(original_node)
    modified_graph = build_graph(modified_node)
    original_result = original_graph.invoke(initial_state.copy())
    modified_result = modified_graph.invoke(initial_state.copy())
    print('[동일한 질문으로 Node 로직 비교]')
    print('질문:', question)
    print('변경 전:', original_result['answer'])
    print('변경 후:', modified_result['answer'])
    print('question 유지:', original_result['question'] == modified_result['question'] == question)
    print('answer 변경:', original_result['answer'] != modified_result['answer'])
