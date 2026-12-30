from src.document_search import document_search

TOOL_REGISTRY = {"document_search": document_search}

def execute_tool(decision):
    if not isinstance(decision, dict):
        raise ValueError("Tool 호출 정보는 Dictionary여야 합니다.")
    name = decision.get("tool")
    if name not in TOOL_REGISTRY:
        raise ValueError(f"지원하지 않는 Tool입니다: {name}")
    args = decision.get("arguments")
    if not isinstance(args, dict) or set(args) != {"query"}:
        raise ValueError("arguments는 query 하나만 포함해야 합니다.")
    return TOOL_REGISTRY[name](**args)
