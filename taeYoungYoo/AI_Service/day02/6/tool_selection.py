import json
from ollama_client import ask_ollama

async def select_tool(message: str, tools: list[dict]) -> dict:
    tool_info = [
        {"name": t["name"], "description": t["description"],
         "input_schema": t["input_schema"]} for t in tools
    ]
    system = (
        "당신은 MCP Tool 선택기입니다. 제공된 Tool 목록에서만 선택하세요. "
        "반드시 JSON 객체만 반환하세요. 형식: "
        '{"tool_name":"도구명 또는 null","arguments":{}}. '
        "Tool이 불필요하면 tool_name을 null로 설정하세요. "
        "정수 합계는 calculate_sum, 단가 곱하기 수량은 calculate_total을 사용하세요. "
        "Tool 목록: " + json.dumps(tool_info, ensure_ascii=False)
    )
    raw = await ask_ollama([
        {"role": "system", "content": system},
        {"role": "user", "content": message}
    ], format_json=True)
    selection = json.loads(raw)
    name = selection.get("tool_name")
    arguments = selection.get("arguments", {})
    if name is not None and name not in {t["name"] for t in tools}:
        raise ValueError(f"등록되지 않은 Tool: {name}")
    if not isinstance(arguments, dict):
        raise ValueError("Tool arguments는 JSON 객체여야 합니다.")
    return {"tool_name": name, "arguments": arguments}
