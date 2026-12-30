from src.indexing import load_pdf, split_documents
from src.config import DATA_DIR

documents = load_pdf(DATA_DIR / '사내규정.pdf')
for chunk_size, overlap in [(300, 50), (600, 100), (1000, 150)]:
    chunks = split_documents(documents, chunk_size=chunk_size, chunk_overlap=overlap)
    print(f'Size={chunk_size}, Overlap={overlap}, Chunks={len(chunks)}')
