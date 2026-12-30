DOCUMENTS = [
    {"id": "DOC001", "title": "무선 마우스 사용 설명서", "content": "무선 마우스 연결 방법과 배터리 교체 방법을 안내합니다.", "source": "mouse_manual.pdf"},
    {"id": "DOC002", "title": "키보드 사용 설명서", "content": "기계식 키보드 연결 및 단축키 설정 방법을 안내합니다.", "source": "keyboard_manual.pdf"},
    {"id": "DOC003", "title": "모니터 설치 가이드", "content": "27인치 모니터 설치 방법과 해상도 설정 방법을 안내합니다.", "source": "monitor_guide.pdf"},
    {"id": "DOC004", "title": "노트북 초기 설정 가이드", "content": "노트북 초기 설정 및 네트워크 연결 방법을 안내합니다.", "source": "laptop_guide.pdf"},
]

def document_search(query: str, top_k: int = 3) -> dict:
    if not isinstance(query, str) or not query.strip():
        return {"status": "error", "error": "검색어를 입력해주세요."}
    if isinstance(top_k, bool) or not isinstance(top_k, int) or top_k < 1:
        return {"status": "error", "error": "top_k는 1 이상의 정수여야 합니다."}
    query = query.strip().lower()
    keywords = query.split()
    results = []
    for doc in DOCUMENTS:
        text = (doc["title"] + " " + doc["content"]).lower()
        score = sum(1 for word in keywords if word in text)
        if score:
            results.append({**doc, "score": score})
    results.sort(key=lambda item: item["score"], reverse=True)
    results = results[:top_k]
    return {"status": "success", "query": query, "top_k": top_k, "count": len(results), "results": results}
