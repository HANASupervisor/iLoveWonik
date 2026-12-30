import json
from jsonschema import Draft202012Validator
from ollama_client import call_ollama

SELECTION_SCHEMA = {
    "type": "object",
    "properties": {"tool_name": {"type": "string"}, "arguments": {"type": "object"}},
    "required": ["tool_name", "arguments"],
    "additionalProperties": False,
}

def build_tool_selection_prompt(user_question: str, tools_metadata: list) -> str:
    tools_json = json.dumps(tools_metadata, ensure_ascii=False, indent=2)
    return f"""당신은 AI Agent의 Tool Selection 담당자입니다.
사용자 질문에 적절한 Tool 하나를 선택하세요.
[규칙]
1. 제공된 Tool 목록에서만 선택하세요.
2. Tool 이름을 정확하게 사용하세요.
3. 필요한 파라미터를 arguments에 작성하세요.
4. JSON 객체 하나만 반환하고 설명이나 Markdown을 추가하지 마세요.
5. 적절한 Tool이 없거나 필수 입력값이 없다면 tool_name은 빈 문자열, arguments는 빈 객체로 반환하세요.
6. 사용자 질문에 없는 값을 임의로 만들어내지 마세요.
[사용 가능한 Tool 목록]
{tools_json}
[사용자 질문]
{user_question}
[출력 형식]
{{"tool_name": "선택된 Tool 이름", "arguments": {{}}}}
"""

def validate_tool_selection(selection: dict, tools_metadata: list) -> dict:
    Draft202012Validator(SELECTION_SCHEMA).validate(selection)
    tool_name, arguments = selection["tool_name"], selection["arguments"]
    tools_map = {tool["name"]: tool for tool in tools_metadata}
    if tool_name == "":
        if arguments:
            raise ValueError("Tool 미선택 시 arguments는 비어 있어야 합니다.")
        return selection
    if tool_name not in tools_map:
        raise ValueError(f"존재하지 않는 Tool: {tool_name}")
    Draft202012Validator(tools_map[tool_name]["parameters"]).validate(arguments)
    return selection

def select_tool(user_question: str, tools_metadata: list) -> dict:
    print("\n[Tool Selection] Ollama 호출")
    prompt = build_tool_selection_prompt(user_question, tools_metadata)
    response_text = call_ollama(prompt, json_mode=True)
    print("[LLM 원본 응답]", response_text)
    try:
        selection = json.loads(response_text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"LLM JSON 파싱 실패: {exc}") from exc
    validated = validate_tool_selection(selection, tools_metadata)
    print("[Tool Selection] 검증 성공")
    return validated
