# AI Agent Day 1 - Part 3
# Mini 실습 ② Operation 변경하기

# 1. Calculator 함수 정의
def calculator(a, b, operation):

    if operation == "add":
        return a + b

    elif operation == "subtract":
        return a - b

    elif operation == "multiply":
        return a * b

    elif operation == "divide":
        if b == 0:
            return "0으로 나눌 수 없습니다."
        return a / b

    else:
        return "지원하지 않는 연산입니다."


# 2. 동일한 입력값 준비
a = 10
b = 5

# 3. Operation 목록
operations = [
    "add",
    "subtract",
    "multiply",
    "divide"
]

# 4. Operation 변경 실행
print("=== Operation 비교 ===")

for operation in operations:
    result = calculator(a, b, operation)

    print(
        f"{operation:10s} -> {result}"
    )


# 5. 지원하지 않는 Operation
print("\n=== 잘못된 Operation ===")

result = calculator(10, 5, "power")
print(result)


# 6. 0으로 나누기
print("\n=== 0으로 나누기 ===")

result = calculator(10, 0, "divide")
print(result)


# 7. 추가 입력값 테스트
print("\n=== 추가 실습 ===")

print(calculator(20, 8, "add"))
print(calculator(20, 8, "subtract"))
print(calculator(6, 4, "multiply"))
print(calculator(20, 4, "divide"))