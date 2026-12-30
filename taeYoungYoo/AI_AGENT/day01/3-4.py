# AI Agent Day 1 - Part 3
# Mini 실습 ④ Tool을 직접 선택하여 실행하기

from datetime import datetime
from zoneinfo import ZoneInfo


# ====================================
# Tool 1: Calculator
# ====================================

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


# ====================================
# Tool 2: Current Time
# ====================================

def get_current_time():

    now = datetime.now(
        ZoneInfo("Asia/Seoul")
    )

    return now.strftime(
        "%Y-%m-%d %H:%M:%S"
    )


# ====================================
# Tool Selection
# ====================================

def execute_tool(tool_name):

    if tool_name == "calculator":

        result = calculator(
            10, 20, "multiply"
        )

    elif tool_name == "get_current_time":

        result = get_current_time()

    else:

        result = "Unknown Tool"

    return result


# ====================================
# Main
# ====================================

if __name__ == "__main__":

    print("=== Tool 1: Calculator ===")

    result = execute_tool("calculator")
    print("Result:", result)

    print("\n=== Tool 2: Current Time ===")

    result = execute_tool("get_current_time")
    print("Result:", result)

    print("\n=== Unknown Tool ===")

    result = execute_tool("search_product")
    print("Result:", result)