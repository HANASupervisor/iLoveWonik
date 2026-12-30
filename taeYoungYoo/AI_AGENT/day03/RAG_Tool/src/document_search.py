from pathlib import Path
import json

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "documents.json"

def load_documents(path=DATA_PATH):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def search_documents(query, documents=None):
    if not isinstance(query, str) or not query.strip():
        raise ValueError("query는 비어 있지 않은 문자열이어야 합니다.")
    documents = load_documents() if documents is None else documents
    for document in documents:
        if document["keyword"] in query:
            return document["content"]
    return "관련 문서를 찾을 수 없습니다."

def document_search(query):
    return search_documents(query)
