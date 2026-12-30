from pathlib import Path
from pypdf import PdfReader


# =========================================
# 1. 프로젝트 경로 설정
# =========================================

BASE_DIR = Path(__file__).resolve().parent.parent

file_path = BASE_DIR / "day02/data" / "사내규정.pdf"

print("=== Mini 실습 ③: 첫 페이지 Text 추출 ===")


# =========================================
# 2. PDF 파일 존재 확인
# =========================================

if not file_path.exists():
    raise FileNotFoundError(
        f"PDF 파일을 찾을 수 없습니다: {file_path}"
    )


# =========================================
# 3. PdfReader로 PDF 열기
# =========================================

reader = PdfReader(str(file_path))

num_pages = len(reader.pages)

print("\n[1] PDF 기본 정보")
print("PDF 파일:", file_path.name)
print("전체 페이지 수:", num_pages)

if num_pages == 0:
    raise ValueError("PDF에 페이지가 없습니다.")


# =========================================
# 4. 첫 번째 페이지 객체 가져오기
# =========================================

first_page = reader.pages[0]

print("\n[2] 첫 번째 페이지 객체")
print("객체 타입:", type(first_page))


# =========================================
# 5. 첫 번째 페이지 Text 추출
# =========================================

text = first_page.extract_text() or ""

print("\n[3] Text Extraction 결과")
print("텍스트 타입:", type(text))
print("텍스트 길이:", len(text))


# =========================================
# 6. 추출된 텍스트 일부 출력
# =========================================

print("\n[4] 첫 페이지 텍스트 미리보기")
print("-" * 50)

print(text[:500])

print("-" * 50)


# =========================================
# 7. 텍스트 추출 여부 확인
# =========================================

print("\n[5] 추출 상태 확인")

if len(text) > 0:
    print("텍스트 추출 성공")
else:
    print("추출된 텍스트가 없습니다.")
    print("PDF가 스캔 문서인지 확인하세요.")


# =========================================
# 8. 두 번째 페이지 Text 추출
# =========================================

if num_pages >= 2:

    second_page = reader.pages[1]

    text2 = second_page.extract_text() or ""

    print("\n[6] 두 번째 페이지 Text 추출")

    print("텍스트 길이:", len(text2))

    print(text2[:300])

    print("\n[7] 페이지별 텍스트 길이 비교")

    print("Page 1:", len(text), "자")
    print("Page 2:", len(text2), "자")

else:
    print("\nPDF가 1페이지이므로 두 번째 페이지 실습을 건너뜁니다.")


print("\n=== Mini 실습 ③ 완료 ===")