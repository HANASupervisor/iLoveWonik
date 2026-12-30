from typing import Any
from mcp_client import open_mcp_session, get_tools
from tool_selection import select_tool
from mcp_tool_executor import execute_tool
from ollama_client import ask_ollama

async def run_agent(
    message: str,
    tools: list[str] | None = None,
    context: dict[str, Any] | None = None,
    options: dict[str, Any] | None = None,
) -> dict:
    """Mini 1의 Agent 실행 흐름을 재사용하고 API용 선택 인자를 추가합니다."""
    if options:
        raise ValueError("이 기초 실습에서는 options를 지원하지 않습니다. 생략하거나 null로 지정하세요.")
    async with open_mcp_session() as session:
        available = await get_tools(session)
        known = {t["name"] for t in available}
        if tools is not None:
            unknown = set(tools) - known
            if unknown:
                raise ValueError(f"등록되지 않은 Tool: {', '.join(sorted(unknown))}")
            available = [t for t in available if t["name"] in tools]
        print("[Tool Discovery]", [t["name"] for t in available])
        selected = await select_tool(message, available)
        print("[Tool Selection]", selected)
        if selected["tool_name"] is None:
            answer = await ask_ollama([{"role": "user", "content": message}])
            return {"status": "success", "answer": answer, "tools": [], "context": context}
        execution = await execute_tool(session, selected["tool_name"], selected["arguments"])
        print("[Tool Execution]", execution)
        answer = await ask_ollama([
            {"role": "system", "content": "Tool 실행 결과만을 근거로 한국어로 간결하게 답하세요."},
            {"role": "user", "content": f"질문: {message}\nTool 결과: {execution['content']}"},
        ])
        return {"status": "success", "answer": answer, "tools": [execution], "context": context}
