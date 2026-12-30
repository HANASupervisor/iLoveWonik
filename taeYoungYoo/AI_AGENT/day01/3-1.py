# AI Agent Day 1 - Part 3
# 1. Calculator 함수 정의
def calculator(a, b, operation):
    """두 숫자에 대한 사칙연산 수행"""

    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    else:
        return "지원하지 않는 연산입니다."


# 2. 기본 연산 실행
print("=== Calculator 기본 실행 ===")
print("덧셈:", calculator(10, 5, "add"))
print("뺄셈:", calculator(10, 3, "subtract"))
print("곱셈:", calculator(4, 6, "multiply"))
print("나눗셈:", calculator(20, 5, "divide"))


# 3. 입력값 변경
print("\n=== 입력값 변경 ===")

print(calculator(100, 25, "add"))
print(calculator(100, 25, "subtract"))
print(calculator(100, 25, "multiply"))
print(calculator(100, 25, "divide"))


# 4. 오류 상황 확인
print("\n=== 오류 상황 ===")

print(calculator(10, 0, "divide"))
print(calculator(10, 5, "power"))


# 5. Return Value 확인
print("\n=== Return Value ===")

result = calculator(30, 20, "add")
print("반환값:", result)
print("반환값 타입:", type(result))

