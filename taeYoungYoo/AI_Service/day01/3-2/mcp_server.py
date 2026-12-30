from mcp.server.fastmcp import FastMCP

mcp = FastMCP("My MCP Server")

@mcp.tool(name="hello", description="이름을 받아 인사말을 반환합니다.")
def hello(name: str) -> str:
    """이름을 받아 인사말을 반환합니다."""
    return f"안녕하세요, {name}님!"

@mcp.tool(
    name="calculator",
    description="두 숫자와 연산자를 입력받아 사칙연산을 수행합니다. 지원 연산자: +, -, *, /",
)
def calculator(a: float, b: float, operator: str) -> str:
    """두 숫자를 계산합니다. operator는 +, -, *, / 중 하나입니다."""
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
