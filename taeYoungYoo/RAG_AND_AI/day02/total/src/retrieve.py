"""질문 Embedding -> Chroma Top-K 검색."""
from functools import lru_cache
import chromadb
from sentence_transformers import SentenceTransformer
from .config import DB_PATH, COLLECTION_NAME, EMBEDDING_MODEL

@lru_cache(maxsize=1)
def get_embedding_model():
    return SentenceTransformer(EMBEDDING_MODEL)

def retrieve(question: str, top_k: int = 3):
    if not question.strip():
        return []
    if top_k < 1:
        raise ValueError('top_k는 1 이상이어야 합니다.')
    client = chromadb.PersistentClient(path=str(DB_PATH))
    collection = client.get_collection(name=COLLECTION_NAME)
    count = collection.count()
    if count == 0:
        return []
    vector = get_embedding_model().encode([question])[0].tolist()
    result = collection.query(
        query_embeddings=[vector], n_results=min(top_k, count),
        include=['documents', 'metadatas', 'distances'])
    chunks = []
    for text, metadata, distance in zip(
        result['documents'][0], result['metadatas'][0], result['distances'][0]
    ):
        chunks.append({
            'content': text,
            'source': metadata.get('source', 'unknown'),
            'page': metadata.get('page'),
            'chunk_no': metadata.get('chunk_no'),
            'distance': float(distance),
        })
    return chunks
