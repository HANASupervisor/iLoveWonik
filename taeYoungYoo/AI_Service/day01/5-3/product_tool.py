from products import PRODUCTS

def product_lookup(product_id: str) -> dict:
    if not isinstance(product_id, str):
        return {"status": "error", "error": "제품 ID는 문자열이어야 합니다."}
    product_id = product_id.strip()
    if not product_id:
        return {"status": "error", "error": "제품 ID를 입력해주세요."}
    product = PRODUCTS.get(product_id)
    if product is None:
        return {"status": "error", "product_id": product_id, "error": "제품을 찾을 수 없습니다."}
    return {"status": "success", "product_id": product_id, **product}
