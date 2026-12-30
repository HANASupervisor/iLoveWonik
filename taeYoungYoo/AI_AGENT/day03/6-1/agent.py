from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from config import TOP_K
from rag_functions import document_search, build_context, build_rag_prompt
from llm_functions import call_llm

class AgentState(TypedDict):
    question: str
    context: str
    sources: list[dict]
    answer: str

def rag_node(state: AgentState) -> dict:
    docs = document_search(state['question'], top_k=TOP_K)
    return {'context': build_context(docs), 'sources': docs}

def llm_node(state: AgentState) -> dict:
    if not state.get('sources'):
        return {'answer': '제공된 문서에서 확인할 수 없습니다.'}
    prompt = build_rag_prompt(state['question'], state['context'])
    return {'answer': call_llm(prompt)}

def build_app():
    graph = StateGraph(AgentState)
    graph.add_node('rag', rag_node)
    graph.add_node('llm', llm_node)
    graph.add_edge(START, 'rag')
    graph.add_edge('rag', 'llm')
    graph.add_edge('llm', END)
    return graph.compile()
