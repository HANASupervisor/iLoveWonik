import chromadb
from src.config import DB_PATH, COLLECTION_NAME

client = chromadb.PersistentClient(path=str(DB_PATH))
collection = client.get_collection(COLLECTION_NAME)
print('Collection:', collection.name)
print('저장 개수:', collection.count())
result = collection.get(limit=3, include=['documents', 'metadatas'])
for i, (doc, meta) in enumerate(zip(result['documents'], result['metadatas']), start=1):
    print(f'\n[Chunk {i}]\n내용: {doc[:200]}\nMetadata: {meta}')
