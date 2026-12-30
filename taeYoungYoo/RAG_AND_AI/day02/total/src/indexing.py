"""PDF Loading -> Chunking -> Embedding -> Chroma 저장."""
from pathlib import Path
import hashlib
import chromadb
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from langchain_text_splitters import RecursiveCharacterTextSplitter
from .config import (DATA_DIR, DB_PATH, COLLECTION_NAME, EMBEDDING_MODEL,
                     CHUNK_SIZE, CHUNK_OVERLAP)

def load_pdf(pdf_path):
    pdf_path = Path(pdf_path)
    if not pdf_path.exists():
        raise FileNotFoundError(f'PDF를 찾을 수 없습니다: {pdf_path}')
    reader = PdfReader(str(pdf_path))
    documents = []
    for page_no, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or '').strip()
        if text:
            documents.append({'text': text, 'source': pdf_path.name, 'page': page_no})
    return documents

def split_documents(documents, chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP):
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    chunks = []
    for doc in documents:
        for chunk_no, text in enumerate(splitter.split_text(doc['text']), start=1):
            chunks.append({'text': text, 'source': doc['source'],
                           'page': doc['page'], 'chunk_no': chunk_no})
    return chunks

def create_embeddings(chunks, model=None):
    if not chunks:
        raise ValueError('Embedding을 생성할 Chunk가 없습니다.')
    model = model or SentenceTransformer(EMBEDDING_MODEL)
    return model.encode([c['text'] for c in chunks], show_progress_bar=True)

def save_to_chroma(chunks, vectors, reset=True):
    DB_PATH.mkdir(parents=True, exist_ok=True)
    client = chromadb.PersistentClient(path=str(DB_PATH))
    if reset:
        try:
            client.delete_collection(COLLECTION_NAME)
        except (ValueError, chromadb.errors.NotFoundError):
            pass
    collection = client.get_or_create_collection(
        name=COLLECTION_NAME, metadata={'hnsw:space': 'cosine'})
    ids = [hashlib.sha256(f"{c['source']}:{c['page']}:{c['chunk_no']}".encode()).hexdigest() for c in chunks]
    if len(chunks) != len(vectors):
        raise ValueError('Chunk와 Embedding 개수가 다릅니다.')
    for start in range(0, len(chunks), 100):
        batch = chunks[start:start+100]
        collection.upsert(
            ids=ids[start:start+100],
            documents=[c['text'] for c in batch],
            embeddings=vectors[start:start+100].tolist(),
            metadatas=[{'source': c['source'], 'page': c['page'],
                        'chunk_no': c['chunk_no']} for c in batch])
    return collection

def index_documents(pdf_paths=None, reset=True):
    pdf_paths = list(pdf_paths) if pdf_paths is not None else sorted(DATA_DIR.glob('*.pdf'))
    if not pdf_paths:
        raise FileNotFoundError(f'PDF 파일이 없습니다: {DATA_DIR}')
    print('[1] PDF Loading')
    documents = []
    for path in pdf_paths:
        documents.extend(load_pdf(path))
    if not documents:
        raise ValueError('추출 가능한 PDF 텍스트가 없습니다. 이미지 PDF는 OCR이 필요합니다.')
    print('추출된 페이지 수:', len(documents))
    print('[2] Chunking')
    chunks = split_documents(documents)
    print('생성된 Chunk 수:', len(chunks))
    print('[3] Embedding')
    vectors = create_embeddings(chunks)
    print('Embedding Shape:', vectors.shape)
    print('[4] Chroma 저장')
    collection = save_to_chroma(chunks, vectors, reset=reset)
    print('[5] Indexing 완료 / Collection:', collection.name, '/ 저장 개수:', collection.count())
    return collection
