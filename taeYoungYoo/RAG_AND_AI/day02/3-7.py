from pathlib import Path
from pypdf import PdfReader
import re
import json


# =========================================
# 1. 프로젝트 경로 설정
# =========================================

BASE_DIR = Path(__file__).resolve().parent.parent

data_dir = BASE_DIR / "Part3/data"

pdf_path = data_dir / "사내규정.pdf"

json_path = data_dir / "pdf_result.json"
txt_path = data_dir / "pdf_result.txt"

print("=== Mini 실습 ⑦: 추출 결과 저장 ===")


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

    # 연속 공백 및 탭 정리
    text = re.sub(r"[ \t]+", " ", text)

    # 과도한 줄바꿈 정리
    text = re.sub(r"\n{3,}", "\n\n", text)

    # 양쪽 공백 제거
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

print("\n[4] Document 생성 완료")
print("Document 수:", len(documents))


# =========================================
# 8. JSON 파일 저장
# =========================================

with open(json_path, "w", encoding="utf-8") as f:
    json.dump(
        documents,
        f,
        ensure_ascii=False,
        indent=2
    )

print("\n[5] JSON 저장 완료")
print("저장 경로:", json_path)


# =========================================
# 9. TXT 파일 저장
# =========================================

with open(txt_path, "w", encoding="utf-8") as f:

    for doc in documents:

        page_number = doc["metadata"]["page"] + 1
        text = doc["page_content"]

        f.write(f"===== Page {page_number} =====\n")
        f.write(text)
        f.write("\n\n")

print("\n[6] TXT 저장 완료")
print("저장 경로:", txt_path)


# =========================================
# 10. 저장 파일 확인
# =========================================

print("\n[7] 저장 파일 확인")

print("JSON 파일 존재:", json_path.exists())
print("TXT 파일 존재:", txt_path.exists())

print(
    "JSON 파일 크기:",
    json_path.stat().st_size,
    "bytes"
)

print(
    "TXT 파일 크기:",
    txt_path.stat().st_size,
    "bytes"
)


# =========================================
# 11. JSON 파일 다시 읽기
# =========================================

with open(json_path, "r", encoding="utf-8") as f:
    loaded_documents = json.load(f)

print("\n[8] JSON 파일 다시 읽기")

print("불러온 Document 수:", len(loaded_documents))


# =========================================
# 12. TXT 파일 다시 읽기
# =========================================

saved_text = txt_path.read_text(encoding="utf-8")

print("\n[9] TXT 파일 다시 읽기")

print("TXT 전체 길이:", len(saved_text))
print("TXT 미리보기:")
print(saved_text[:300])


# =========================================
# 13. 저장 결과 검증
# =========================================

print("\n[10] 저장 결과 검증")

assert len(documents) == len(loaded_documents)

assert documents == loaded_documents

print("Document 수 검증 완료")
print("Text 및 Metadata 검증 완료")
print("JSON 저장 및 복원 검증 완료")


# =========================================
# 14. 최종 결과 출력
# =========================================

print("\n[11] 최종 결과")

print("원본 PDF:", pdf_path.name)
print("전체 페이지 수:", total_pages)
print("Document 수:", len(documents))
print("JSON 파일:", json_path.name)
print("TXT 파일:", txt_path.name)

print("\n=== Mini 실습 ⑦ 완료 ===")