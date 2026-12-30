import sys
from pathlib import Path
import chromadb
import pypdf
import sentence_transformers
import ollama
from src.config import DATA_DIR, EMBEDDING_MODEL, OLLAMA_MODEL

print('Python:', sys.version.split()[0])
print('PDF 파일:', [p.name for p in DATA_DIR.glob('*.pdf')])
print('Embedding 모델:', EMBEDDING_MODEL)
print('Ollama 모델:', OLLAMA_MODEL)
print('패키지 Import: OK')
try:
    models = ollama.list()
    print('Ollama 연결: OK')
except Exception as exc:
    print('Ollama 연결 실패:', exc)
