import json
from jsonschema import Draft202012Validator, ValidationError
from ollama_client import call_ollama

SELECTION_SCHEMA = {
    'type': 'object',
    'properties': {'tool_name': {'type': 'string'}, 'arguments': {'type': 'object'}},
    'required': ['tool_name', 'arguments'],
    'additionalProperties': False,
}


def build_tool_selection_prompt(user_question: str, tools_metadata: list, feedback: str = '') -> str:
    # Expose only actual argument names/types, not the schema wrapper named 'properties'.
    simplified = []
    for tool in tools_metadata:
        schema = tool['parameters']
        simplified.append({
            'name': tool['name'],
            'description': tool.get('description', ''),
            'arguments': {name: spec.get('type', 'string') for name, spec in schema.get('properties', {}).items()},
            'required_arguments': schema.get('required', []),
        })
    return f'''질문에 맞는 Tool을 하나 선택하고 실제 인자를 추출하세요.
Tool 인자는 arguments 바로 아래에 넣으세요. properties, proies 등으로 감싸지 마세요.
질문에 없는 값은 만들어 내지 마세요. 필요한 인자가 없으면 tool_name을 빈 문자열로 설정하세요.
반드시 JSON 객체 하나만 출력하세요.
예시: 질문 '3 더하기 5는?' -> {{"tool_name":"calculate_sum","arguments":{{"a":3,"b":5}}}}
예시: 질문 '제품 P001 조회' -> {{"tool_name":"get_product_info","arguments":{{"product_id":"P001"}}}}
Tool 목록: {json.dumps(simplified, ensure_ascii=False)}
질문: {user_question}
{('이전 응답 검증 실패: ' + feedback) if feedback else ''}
출력 JSON:'''


def normalize_arguments(selection: dict, tools_metadata: list) -> dict:
    """Unwrap an unambiguous accidental schema wrapper; never invent values."""
    if not isinstance(selection, dict):
        return selection
    tools_map = {t['name']: t for t in tools_metadata}
    tool = tools_map.get(selection.get('tool_name'))
    args = selection.get('arguments')
    if not tool or not isinstance(args, dict):
        return selection
    expected = set(tool['parameters'].get('properties', {}))
    if len(args) == 1:
        wrapper, nested = next(iter(args.items()))
        if wrapper not in expected and isinstance(nested, dict) and nested and set(nested).issubset(expected):
            print(f'[Arguments 정규화] 불필요한 래퍼 제거: {wrapper}')
            return {**selection, 'arguments': nested}
    return selection


def validate_tool_selection(selection: dict, tools_metadata: list) -> dict:
    Draft202012Validator(SELECTION_SCHEMA).validate(selection)
    tools_map = {t['name']: t for t in tools_metadata}
    name, arguments = selection['tool_name'], selection['arguments']
    if not name:
        if arguments:
            raise ValueError('Tool 미선택 시 arguments는 비어 있어야 합니다.')
        return selection
    if name not in tools_map:
        raise ValueError(f'존재하지 않는 Tool: {name}')
    Draft202012Validator(tools_map[name]['parameters']).validate(arguments)
    return selection


def select_tool(user_question: str, tools_metadata: list) -> dict:
    feedback = ''
    for attempt in range(2):
        print(f'[Tool Selection] Ollama 호출 ({attempt + 1}/2)')
        raw = call_ollama(build_tool_selection_prompt(user_question, tools_metadata, feedback), json_mode=True)
        print('[LLM 원본 응답]', raw)
        try:
            selection = normalize_arguments(json.loads(raw), tools_metadata)
            return validate_tool_selection(selection, tools_metadata)
        except (json.JSONDecodeError, ValidationError, ValueError) as exc:
            feedback = str(exc)
            print(f'[검증 실패] {type(exc).__name__}: {exc}')
    raise ValueError('2회 시도 후에도 유효한 Tool Selection 결과를 생성하지 못했습니다.')
