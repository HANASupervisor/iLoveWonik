from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / 'data'
DB_PATH = ROOT / 'db' / 'company_chroma'
COLLECTION_NAME = 'company_docs'
EMBEDDING_MODEL = 'snunlp/KR-SBERT-V40K-klueNLI-augSTS'
OLLAMA_MODEL = 'gemma3:1b'
CHUNK_SIZE = 600
CHUNK_OVERLAP = 100
NO_ANSWER = '제공된 문서에서 확인할 수 없습니다.'
