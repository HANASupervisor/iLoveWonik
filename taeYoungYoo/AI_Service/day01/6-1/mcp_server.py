from mcp.server.fastmcp import FastMCP

mcp = FastMCP("MultiToolServer")


@mcp.tool()
def calculate_sum(a: int, b: int) -> int:
    """두 정수를 더한 결과를 반환합니다."""
    return a + b


@mcp.tool()
def get_product_info(product_id: str) -> dict:
    """제품 ID를 입력받아 제품 정보를 조회합니다."""
    products = {
        "P001": {"product_id": "P001", "name": "무선 이어폰", "price": 129000, "stock": 15},
        "P002": {"product_id": "P002", "name": "블루투스 스피커", "price": 89000, "stock": 3},
    }
    return products.get(product_id, {"error": "제품을 찾을 수 없습니다."})


@mcp.tool()
def search_document(query: str) -> dict:
    """키워드를 이용해 문서를 검색합니다."""
    documents = {
        "MCP": "MCP는 AI와 외부 도구를 연결하는 프로토콜입니다.",
        "RAG": "RAG는 검색 결과를 활용해 답변을 생성하는 기술입니다.",
        "Ollama": "Ollama는 로컬 LLM 실행 도구입니다.",
    }
    results = [
        {"keyword": key, "content": value}
        for key, value in documents.items()
        if query.lower() in key.lower() or query.lower() in value.lower()
    ]
    return {"results": results}


if __name__ == "__main__":
    mcp.run(transport="stdio")
