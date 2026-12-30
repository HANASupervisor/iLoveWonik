DOCUMENT_SEARCH_TOOL = {
    "type": "function",
    "function": {
        "name": "document_search",
        "description": "회사 규정과 내부 문서에 대한 질문에서 관련 문서 내용을 검색합니다.",
        "parameters": {
            "type": "object",
            "properties": {"query": {"type": "string", "description": "검색할 질문"}},
            "required": ["query"],
            "additionalProperties": False
        }
    }
}
