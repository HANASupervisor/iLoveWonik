from pathlib import Path
from pypdf import PdfReader
import re


# =========================================
# 1. 프로젝트 경로 설정
# =========================================

BASE_DIR = Path(__file__).resolve().parent.parent

pdf_path = BASE_DIR / "day02/data" / "사내규정.pdf"

print("=== Mini 실습 ⑥: Metadata 추가 ===")


# =========================================
# 2. PDF 파일 존재 확인
# =========================================

if not pdf_path.exists():
    raise FileNotFoundError(
        f"PDF 파일을 찾을 수 없습니다: {pdf_path}"
    )


# =========================================
# 3. PDF 파일 열기
# =========================================

reader = PdfReader(str(pdf_path))

total_pages = len(reader.pages)

file_name = pdf_path.name
document_title = pdf_path.stem

print("\n[1] PDF 기본 정보")
print("파일명:", file_name)
print("문서 제목:", document_title)
print("전체 페이지 수:", total_pages)


# =========================================
# 4. 전체 페이지 Raw Text 추출
# =========================================

all_text = []

for page in reader.pages:
    text = page.extract_text() or ""
    all_text.append(text)

print("\n[2] Raw Text 추출 완료")
print("추출 페이지 수:", len(all_text))


# =========================================
# 5. Cleaning 함수 정의
# =========================================

def clean_text(text):

    text = re.sub(r"[ \t]+", " ", text)

    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


# =========================================
# 6. 전체 페이지 Cleaning
# =========================================

cleaned_texts = []

for text in all_text:
    cleaned = clean_text(text)
    cleaned_texts.append(cleaned)

print("\n[3] Text Cleaning 완료")
print("Cleaning 페이지 수:", len(cleaned_texts))


# =========================================
# 7. Metadata + Document 생성
# =========================================

documents = []

for page_index, text in enumerate(cleaned_texts):

    metadata = {
        "source": file_name,
        "page": page_index,
        "total_pages": total_pages,
        "title": document_title
    }

    document = {
        "page_content": text,
        "metadata": metadata
    }

    documents.append(document)

print("\n[4] Metadata 추가 완료")
print("Document 수:", len(documents))


# =========================================
# 8. 첫 번째 Document 확인
# =========================================

if documents:

    first_doc = documents[0]

    print("\n[5] 첫 번째 Document 확인")

    print("page_content:")
    print(first_doc["page_content"][:300])

    print("\nmetadata:")
    print(first_doc["metadata"])


# =========================================
# 9. 페이지별 Document 확인
# =========================================

print("\n[6] 페이지별 Document 정보")

for doc in documents:

    text = doc["page_content"]
    metadata = doc["metadata"]

    print("-" * 40)

    print("파일명:", metadata["source"])
    print("페이지:", metadata["page"] + 1)
    print("전체 페이지:", metadata["total_pages"])
    print("문서 제목:", metadata["title"])
    print("텍스트 길이:", len(text))


# =========================================
# 10. Document 구조 검증
# =========================================

print("\n[7] Document 구조 검증")

assert len(documents) == total_pages

for i, doc in enumerate(documents):

    assert isinstance(doc["page_content"], str)
    assert isinstance(doc["metadata"], dict)

    assert doc["metadata"]["source"] == file_name
    assert doc["metadata"]["page"] == i
    assert doc["metadata"]["total_pages"] == total_pages
    assert doc["metadata"]["title"] == document_title

    assert doc["page_content"] == cleaned_texts[i]

print("Document 구조 검증 완료")


print("\n=== Mini 실습 ⑥ 완료 ===")