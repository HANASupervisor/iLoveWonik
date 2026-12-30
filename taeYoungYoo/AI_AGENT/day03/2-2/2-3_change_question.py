from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class AgentState(TypedDict):
    question: str
    answer: str

def hello_node(state: AgentState) -> dict[str, str]:
    question = state['question']
    return {'answer': f"안녕하세요! '{question}' 질문을 받았습니다."}

def build_graph():
    builder = StateGraph(AgentState)
    builder.add_node('hello', hello_node)
    builder.add_edge(START, 'hello')
    builder.add_edge('hello', END)
    return builder.compile()

if __name__ == '__main__':
    graph = build_graph()
    for question in ['LangGraph란?', 'Node란 무엇인가?', 'State는 무엇인가?']:
        result = graph.invoke({'question': question, 'answer': ''})
        print('질문:', result['question'])
        print('답변:', result['answer'])
        print('-' * 40)
