from pathlib import Path
from pypdf import PdfReader
import re


# =========================================
# 1. 프로젝트 경로 설정
# =========================================

BASE_DIR = Path(__file__).resolve().parent.parent

pdf_path = BASE_DIR / "day02/data" / "사내규정.pdf"

print("=== Mini 실습 ⑤: Text Cleaning ===")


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

num_pages = len(reader.pages)

print("\n[1] PDF 기본 정보")
print("파일명:", pdf_path.name)
print("전체 페이지 수:", num_pages)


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
    text = text.strip()

    return text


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
# 7. Before / After 비교
# =========================================

print("\n[4] Before / After 비교")

if all_text:

    raw_text = all_text[0]
    cleaned_text = cleaned_texts[0]

    print("\n--- Before ---")
    print(raw_text[:500])

    print("\n--- After ---")
    print(cleaned_text[:500])

    print("\nBefore 길이:", len(raw_text))
    print("After 길이:", len(cleaned_text))


# =========================================
# 8. 페이지별 길이 비교
# =========================================

print("\n[5] 페이지별 Cleaning 결과")

for i, (raw, cleaned) in enumerate(
    zip(all_text, cleaned_texts),
    start=1
):
    print(
        f"Page {i}: "
        f"Before={len(raw)}, "
        f"After={len(cleaned)}"
    )


# =========================================
# 9. 페이지 수 검증
# =========================================

print("\n[6] Cleaning 결과 검증")

assert len(all_text) == len(cleaned_texts)

print("페이지 수 검증 완료")


# =========================================
# 10. 빈 텍스트 페이지 확인
# =========================================

empty_pages = []

for page_number, text in enumerate(
    cleaned_texts,
    start=1
):
    if not text:
        empty_pages.append(page_number)

print("빈 텍스트 페이지:", empty_pages)


# =========================================
# 11. 전체 텍스트 길이 비교
# =========================================

raw_total = sum(len(text) for text in all_text)

cleaned_total = sum(
    len(text) for text in cleaned_texts
)

print("\n[7] 전체 Text 길이 비교")

print("Before 전체 길이:", raw_total)
print("After 전체 길이:", cleaned_total)
print("정리된 문자 수:", raw_total - cleaned_total)


print("\n=== Mini 실습 ⑤ 완료 ===")