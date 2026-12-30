from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Training Tools")

PRODUCTS = {
    "P001": {"name": "무선 마우스", "price": 12500},
    "P002": {"name": "키보드", "price": 35000},
}
DOCUMENTS = {
    "휴가": "연차 휴가는 회사의 휴가 규정에 따라 신청합니다.",
    "배송": "배송 상태는 주문 내역에서 조회할 수 있습니다.",
}

@mcp.tool()
def calculate_sum(a: int, b: int) -> int:
    """두 정수의 합을 계산합니다. 총액 계산에는 단가와 수량의 곱셈이 필요하므로 이 Tool은 사용하지 않습니다."""
    return a + b

@mcp.tool()
def calculate_total(unit_price: int, quantity: int) -> int:
    """상품 단가와 수량을 곱하여 총액을 계산합니다."""
    return unit_price * quantity

@mcp.tool()
def get_product_info(product_id: str) -> dict:
    """상품 ID로 상품명과 가격을 조회합니다."""
    return PRODUCTS.get(product_id, {"error": "상품을 찾을 수 없습니다."})

@mcp.tool()
def search_document(query: str) -> str:
    """질문에 관련된 사내 문서 내용을 검색합니다."""
    return next((v for k, v in DOCUMENTS.items() if k in query), "관련 문서를 찾지 못했습니다.")

if __name__ == "__main__":
    mcp.run(transport="stdio")
