CALCULATOR_TOOL = {
    "type": "function",
    "function": {
        "name": "calculator",
        "description": "두 숫자의 덧셈, 뺄셈, 곱셈, 나눗셈을 수행합니다.",
        "parameters": {
            "type": "object",
            "properties": {
                "a": {"type": "number", "description": "첫 번째 숫자"},
                "b": {"type": "number", "description": "두 번째 숫자"},
                "op": {"type": "string", "enum": ["+", "-", "*", "/"], "description": "연산자"}
            },
            "required": ["a", "b", "op"],
            "additionalProperties": False
        }
    }
}
TOOLS = [CALCULATOR_TOOL]
