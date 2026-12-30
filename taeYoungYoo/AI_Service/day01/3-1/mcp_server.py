"""Part 3 - Mini 실습 ①: Simple MCP Server."""
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("My MCP Server")

@mcp.tool(name="hello", description="이름을 받아 인사말을 반환합니다.")
def hello(name: str) -> str:
    """입력받은 이름을 사용하여 인사말을 반환합니다."""
    return f"안녕하세요, {name}님!"

if __name__ == "__main__":
    mcp.run(transport="stdio")
