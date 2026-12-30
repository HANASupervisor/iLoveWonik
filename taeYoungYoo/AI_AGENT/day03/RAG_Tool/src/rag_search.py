"""선택 실습: PDF 문서를 임베딩하고 Chroma에 저장한 후 의미 검색합니다."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "chroma_db"
COLLECTION_NAME = "company_policy_part4"
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

def _dependencies():
    try:
        import chromadb
        from sentence_transformers import SentenceTransformer
    except ImportError as exc:
        raise RuntimeError("pip install -r requirements-rag.txt 실행이 필요합니다.") from exc
    return chromadb, SentenceTransformer

def index_documents():
    chromadb, SentenceTransformer = _dependencies()
    model = SentenceTransformer(MODEL_NAME)
    client = chromadb.PersistentClient(path=str(DB_PATH))
    collection = client.get_or_create_collection(COLLECTION_NAME, metadata={"hnsw:space": "cosine"})
    data = json.loads((ROOT / "data" / "documents.json").read_text(encoding="utf-8"))
    texts = [x["content"] for x in data]
    embeddings = model.encode(texts).tolist()
    collection.upsert(ids=[f"doc-{i+1}" for i in range(len(data))], documents=texts,
        embeddings=embeddings, metadatas=[{"source":x["source"],"page":x["page"],"title":x["title"]} for x in data])
    return collection.count()

def rag_search_documents(query, top_k=3):
    if not isinstance(query,str) or not query.strip():
        raise ValueError("검색 질문을 입력하세요.")
    chromadb, SentenceTransformer = _dependencies()
    model = SentenceTransformer(MODEL_NAME)
    client = chromadb.PersistentClient(path=str(DB_PATH))
    collection = client.get_collection(COLLECTION_NAME)
    if collection.count() == 0:
        return []
    embedding = model.encode([query]).tolist()
    result = collection.query(query_embeddings=embedding,n_results=min(top_k,collection.count()),include=["documents","metadatas","distances"])
    return [{"content":doc,"metadata":meta,"distance":dist} for doc,meta,dist in zip(result["documents"][0],result["metadatas"][0],result["distances"][0])]

def document_search(query):
    return rag_search_documents(query)
