import math

def calculator(a: float, b: float, operation: str) -> dict:
    if any(isinstance(x, bool) or not isinstance(x, (int, float)) for x in (a, b)):
        return {"status": "error", "error": "a와 b는 숫자여야 합니다."}
    if not all(math.isfinite(x) for x in (a, b)):
        return {"status": "error", "error": "유한한 숫자만 입력할 수 있습니다."}
    if operation == "add":
        result = a + b
    elif operation == "sub":
        result = a - b
    elif operation == "mul":
        result = a * b
    elif operation == "div":
        if b == 0:
            return {"status": "error", "error": "0으로 나눌 수 없습니다."}
        result = a / b
    else:
        return {"status": "error", "error": f"지원하지 않는 연산: {operation}"}
    if not math.isfinite(result):
        return {"status": "error", "error": "계산 결과가 허용 범위를 벗어났습니다."}
    return {"status": "success", "operation": operation, "a": a, "b": b, "result": result}
