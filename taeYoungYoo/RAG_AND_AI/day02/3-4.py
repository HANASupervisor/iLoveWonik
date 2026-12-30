from pathlib import Path
from pypdf import PdfReader


# =========================================
# 1. 프로젝트 경로 설정
# =========================================

BASE_DIR = Path(__file__).resolve().parent.parent

pdf_path = BASE_DIR / "Part3/data" / "사내규정.pdf"

print("=== Mini 실습 ④: 전체 페이지 Text 추출 ===")


# =========================================
# 2. PDF 파일 존재 확인
# =========================================

if not pdf_path.exists():
    raise FileNotFoundError(
        f"PDF 파일을 찾을 수 없습니다: {pdf_path}"
    )


# =========================================
# 3. PdfReader로 PDF 파일 열기
# =========================================

reader = PdfReader(str(pdf_path))

num_pages = len(reader.pages)

print("\n[1] PDF 기본 정보")
print("파일명:", pdf_path.name)
print("전체 페이지 수:", num_pages)


# =========================================
# 4. 전체 페이지 Text 추출
# =========================================

all_text = []

print("\n[2] 전체 페이지 Text Extraction")

for page_number, page in enumerate(
    reader.pages,
    start=1
):
    text = page.extract_text() or ""

    all_text.append(text)

    print(
        f"Page {page_number}: {len(text)}자"
    )


# =========================================
# 5. 페이지별 텍스트 미리보기
# =========================================

print("\n[3] 페이지별 Text 미리보기")

for page_number, text in enumerate(
    all_text,
    start=1
):
    print(f"\n--- Page {page_number} ---")

    print(text[:200])

    print("-" * 40)


# =========================================
# 6. 전체 추출 결과 검증
# =========================================

print("\n[4] 전체 추출 결과 검증")

pdf_page_count = len(reader.pages)
extracted_page_count = len(all_text)

print("PDF 페이지 수:", pdf_page_count)
print("추출 데이터 수:", extracted_page_count)

if pdf_page_count == extracted_page_count:
    print("모든 페이지 반복 처리 완료")
else:
    print("페이지 수 불일치")


# =========================================
# 7. 빈 텍스트 페이지 확인
# =========================================

print("\n[5] 빈 텍스트 페이지 확인")

empty_pages = []

for page_number, text in enumerate(
    all_text,
    start=1
):
    if not text.strip():
        empty_pages.append(page_number)

print("빈 텍스트 페이지:", empty_pages)


# =========================================
# 8. 전체 텍스트 길이 확인
# =========================================

total_characters = sum(
    len(text) for text in all_text
)

print("\n[6] 전체 Text 정보")

print("전체 페이지 수:", len(all_text))
print("전체 텍스트 길이:", total_characters)


print("\n=== Mini 실습 ④ 완료 ===")