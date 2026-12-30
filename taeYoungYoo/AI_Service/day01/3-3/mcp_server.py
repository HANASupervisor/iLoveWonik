from mcp.server.fastmcp import FastMCP

mcp = FastMCP("My MCP Server")

@mcp.tool(name="hello", description="이름을 받아 인사말을 반환합니다.")
def hello(name: str) -> str:
    return f"안녕하세요, {name}님!"

@mcp.tool(
    name="calculate",
    description=(
        "두 숫자에 대해 사칙연산을 수행합니다. "
        "지원 연산자는 +, -, *, / 입니다. "
        "a와 b에 숫자를 입력하고 operator에 연산자를 입력하세요. "
        "예: a=10, b=5, operator='+'"
    ),
)
def calculator(a: float, b: float, operator: str) -> str:
    if operator == "+":
        return str(a + b)
    elif operator == "-":
        return str(a - b)
    elif operator == "*":
        return str(a * b)
    elif operator == "/":
        if b == 0:
            return "0으로 나눌 수 없습니다."
        return str(a / b)
    return "지원하지 않는 연산자입니다. (+, -, *, / 사용 가능)"

if __name__ == "__main__":
    mcp.run(transport="stdio")
