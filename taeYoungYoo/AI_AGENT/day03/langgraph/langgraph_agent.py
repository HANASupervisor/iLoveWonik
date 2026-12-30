"""동일한 Agent를 LangGraph Node와 Edge로 구현."""
from typing import Literal, TypedDict
from langgraph.graph import END, START, StateGraph
from tools import calculator, classify, document_search, general_answer


class AgentState(TypedDict):
    question: str
    route: str
    answer: str


def router_node(state: AgentState) -> dict:
    return {"route": classify(state["question"])}


def document_node(state: AgentState) -> dict:
    return {"answer": document_search(state["question"])}


def calculator_node(state: AgentState) -> dict:
    return {"answer": calculator(state["question"])}


def llm_node(state: AgentState) -> dict:
    # 실제 LLM 호출이 아닌 교육용 모의 답변
    return {"answer": general_answer(state["question"])}


def output_node(state: AgentState) -> dict:
    return {}  # 공통 종료 전 단계. State는 그대로 유지됩니다.


def select_route(state: AgentState) -> Literal["document", "calculator", "general"]:
    route = state["route"]
    if route in ("document", "calculator"):
        return route
    return "general"


def build_graph():
    builder = StateGraph(AgentState)
    builder.add_node("router", router_node)
    builder.add_node("document", document_node)
    builder.add_node("calculator", calculator_node)
    builder.add_node("general", llm_node)
    builder.add_node("output", output_node)
    builder.add_edge(START, "router")
    builder.add_conditional_edges(
        "router", select_route,
        {"document": "document", "calculator": "calculator", "general": "general"},
    )
    builder.add_edge("document", "output")
    builder.add_edge("calculator", "output")
    builder.add_edge("general", "output")
    builder.add_edge("output", END)
    return builder.compile()


graph = build_graph()


def run_agent(question: str) -> AgentState:
    return graph.invoke({"question": question, "route": "", "answer": ""})


if __name__ == "__main__":
    for question in ("회사 휴가 규정을 알려줘", "12와 23을 더해 계산해 줘", "안녕하세요"):
        print(run_agent(question))
