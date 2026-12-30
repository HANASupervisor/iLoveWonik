import json
from jsonschema import Draft202012Validator
from ollama_client import call_ollama

SELECTION_SCHEMA = {
    'type': 'object',
    'properties': {'tool_name': {'type': 'string'}, 'arguments': {'type': 'object'}},
    'required': ['tool_name', 'arguments'],
    'additionalProperties': False,
}

def build_tool_selection_prompt(user_question: str, tools_metadata: list) -> str:
    tools_json = json.dumps(tools_metadata, ensure_ascii=False, indent=2)
    return f'''당신은 AI Agent의 Tool Selection 담당자입니다.
사용자의 질문에 가장 적합한 Tool 하나를 선택하세요.

[규칙]
1. 반드시 제공된 Tool 목록에서만 선택하세요.
2. Tool 이름은 정확히 작성하세요.
3. 필요한 파라미터를 arguments에 작성하세요.
4. JSON 객체 하나만 반환하고 Markdown이나 설명은 추가하지 마세요.
5. 적절한 Tool이 없거나 필수 파라미터가 부족하면 tool_name은 빈 문자열, arguments는 빈 객체로 반환하세요.
6. 질문에 없는 제품 ID나 숫자를 임의로 만들어 내지 마세요.

[사용 가능한 Tool 목록]
{tools_json}

[사용자 질문]
{user_question}

[출력 형식]
{{"tool_name": "선택된 Tool 이름 또는 빈 문자열", "arguments": {{}}}}
'''

def validate_tool_selection(selection: dict, tools_metadata: list) -> dict:
    Draft202012Validator(SELECTION_SCHEMA).validate(selection)
    tools_map = {t['name']: t for t in tools_metadata}
    name, arguments = selection['tool_name'], selection['arguments']
    if name == '':
        if arguments:
            raise ValueError('Tool 미선택 시 arguments는 비어 있어야 합니다.')
        return selection
    if name not in tools_map:
        raise ValueError(f'존재하지 않는 Tool: {name}')
    Draft202012Validator(tools_map[name]['parameters']).validate(arguments)
    return selection

def select_tool(user_question: str, tools_metadata: list) -> dict:
    prompt = build_tool_selection_prompt(user_question, tools_metadata)
    print('[Tool Selection] Ollama 호출')
    raw = call_ollama(prompt, json_mode=True)
    print('[LLM 원본 응답]', raw)
    try:
        selection = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ValueError(f'LLM JSON 파싱 오류: {exc}') from exc
    return validate_tool_selection(selection, tools_metadata)
