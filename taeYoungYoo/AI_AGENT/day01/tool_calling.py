# 사용자 질문
# LLM(Decision)
# Tool 요청(Tool Request)
# Python실행
# LLM 답변 생성
import inspect
import json
from pathlib import Path

def calculator(a: float, b: float, operation: str) -> float:
    """두 숫자의 사칙연산을 수행한다."""
    if operation == "+":
        return a + b
    if operation == "-":
        return a - b
    if operation == "*":
        return a * b
    if operation == "/":
        if b == 0:
            raise ValueError("0으로 나눌 수 없습니다.")
        return a / b
    raise ValueError("지원하지 않는 연산입니다.")


def main():
    definition = json.loads(Path(__file__).with_name('tool_definition.json').read_text(encoding='utf-8'))
    print("[Tool Name]", calculator.__name__)
    print("[Description]", inspect.getdoc(calculator))
    print("[Parameter]", inspect.signature(calculator))
    print("[Tool Definition]", json.dumps(definition, ensure_ascii=False, indent=2))
    for op in ["+", "-", "*", "/"]:
        print(f"[Return] calculator(10, 5, {op!r}) = {calculator(10, 5, op)}")


if __name__ == '__main__':
    main()
























