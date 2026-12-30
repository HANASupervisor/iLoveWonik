import re
import chromadb
from config import DATA_DIR, DB_DIR, COLLECTION_NAME
from rag_functions import get_embedder

def load_sections(path):
    text = path.read_text(encoding='utf-8')
    chunks = re.split(r'(?=^\[.+\]$)', text, flags=re.MULTILINE)
    return [chunk.strip() for chunk in chunks if chunk.strip()]

def main():
    path = DATA_DIR / 'company_rules.txt'
    chunks = load_sections(path)
    model = get_embedder()
    embeddings = model.encode(chunks, normalize_embeddings=True).tolist()
    client = chromadb.PersistentClient(path=str(DB_DIR))
    collection = client.get_or_create_collection(COLLECTION_NAME, metadata={'hnsw:space': 'cosine'})
    ids = [f'rule-{i:03d}' for i in range(1, len(chunks) + 1)]
    metadata = [{'source': path.name, 'section': chunk.splitlines()[0].strip('[]')} for chunk in chunks]
    collection.upsert(ids=ids, documents=chunks, embeddings=embeddings, metadatas=metadata)
    print(f'저장 완료: {collection.count()}개 문서 조각 / {DB_DIR}')

if __name__ == '__main__':
    main()
