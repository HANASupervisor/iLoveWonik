"""Part 2 Mini Lab 1: First LangGraph Node."""
from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class AgentState(TypedDict):
    question: str
    answer: str


def hello_node(state: AgentState) -> dict[str, str]:
    question = state["question"]
    print("[Hello Node 실행]")
    print("입력 질문:", question)
    return {"answer": f"입력한 질문: {question}"}


def build_graph():
    builder = StateGraph(AgentState)
    builder.add_node("hello", hello_node)
    builder.add_edge(START, "hello")
    builder.add_edge("hello", END)
    return builder.compile()


def main():
    graph = build_graph()
    result = graph.invoke({"question": "AI Agent란?", "answer": ""})
    print("\n[최종 State]")
    print(result)


if __name__ == "__main__":
    main()