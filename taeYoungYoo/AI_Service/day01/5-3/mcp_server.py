from mcp.server.fastmcp import FastMCP
from calculator import calculator
from product_tool import product_lookup
from document_tool import document_search

mcp = FastMCP("multi-tool-server")

@mcp.tool()
def calculator_tool(a: float, b: float, operation: str) -> dict:
    """두 숫자에 대해 add/sub/mul/div 연산을 수행합니다."""
    return calculator(a, b, operation)

@mcp.tool()
def product_lookup_tool(product_id: str) -> dict:
    """제품 ID로 제품명, 가격, 재고, 설명을 조회합니다."""
    return product_lookup(product_id)

@mcp.tool()
def document_search_tool(query: str, top_k: int = 3) -> dict:
    """제품 관련 문서를 키워드로 검색합니다."""
    return document_search(query, top_k)

if __name__ == "__main__":
    mcp.run(transport="stdio")
