def calculator(a: float, b: float, op: str) -> float:
    """두 수의 사칙연산을 수행합니다."""
    if op == "+": return a + b
    if op == "-": return a - b
    if op == "*": return a * b
    if op == "/":
        if b == 0: raise ValueError("0으로 나눌 수 없습니다.")
        return a / b
    raise ValueError(f"지원하지 않는 연산자: {op}")

if __name__ == "__main__":
    print(calculator(125, 30, "*"))
    print(calculator(25, 17, "+"))
