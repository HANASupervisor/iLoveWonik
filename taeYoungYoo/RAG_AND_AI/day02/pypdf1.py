from pypdf import PdfReader
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json


def extract_pdf_with_metadata(pdf_path):
    pdf_path = Path(pdf_path)
    reader = PdfReader(str(pdf_path))

    # PDF 자체 메타데이터
    pdf_meta = reader.metadata

    # 파일 내용 기반 문서 ID
    document_id = hashlib.sha256(
        pdf_path.read_bytes()
    ).hexdigest()[:16]

    total_pages = len(reader.pages)
    results = []

    for page_num, page in enumerate(reader.pages, start=1):

        # 텍스트 추출
        text = page.extract_text() or ""

        if not text.strip():
            continue

        # 메타데이터 자동 생성
        metadata = {
            "document_id": document_id,
            "source": pdf_path.name,
            "page": page_num,
            "total_pages": total_pages,
            "title": (
                str(pdf_meta.title)
                if pdf_meta and pdf_meta.title
                else pdf_path.stem
            ),
            "author": (
                str(pdf_meta.author)
                if pdf_meta and pdf_meta.author
                else ""
            ),
            "char_count": len(text),
            "extracted_at": datetime.now(
                timezone.utc
            ).isoformat()
        }

        results.append({
            "text": text,
            "metadata": metadata
        })

    return results


# 실행
documents = extract_pdf_with_metadata(
    "company_policy.pdf"
)

# JSON 저장
with open("documents.json", "w", encoding="utf-8") as f:
    json.dump(
        documents,
        f,
        ensure_ascii=False,
        indent=2
    )

print(f"추출된 페이지: {len(documents)}")

for doc in documents:
    print(doc["metadata"])