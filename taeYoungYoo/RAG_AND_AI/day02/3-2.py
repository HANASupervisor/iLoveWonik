from pathlib import Path
from pypdf import PdfReader


# =========================================
# 1. 프로젝트 경로 설정
# =========================================

BASE_DIR = Path(__file__).resolve().parent.parent

file_path = BASE_DIR / "day02/data" / "사내규정.pdf"

print("=== Mini 실습 ②: PDF 파일 열기 ===")
print("PDF 파일:", file_path)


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

print("\n[1] PDF 파일 열기")
print("PDF가 정상적으로 열렸습니다.")


# =========================================
# 4. 전체 페이지 수 확인
# =========================================

num_pages = len(reader.pages)

print("\n[2] PDF 기본 정보")
print("전체 페이지 수:", num_pages)


# =========================================
# 5. 첫 번째 페이지 객체 확인
# =========================================

if num_pages > 0:

    first_page = reader.pages[0]

    print("\n[3] 첫 번째 페이지")
    print("페이지 인덱스:", 0)
    print("페이지 객체 타입:", type(first_page))


# =========================================
# 6. 다른 페이지 객체 확인
# =========================================

print("\n[4] 페이지별 객체 확인")

for i in range(min(3, num_pages)):

    page = reader.pages[i]

    print(
        f"Page {i + 1}: {type(page).__name__}"
    )


# =========================================
# 7. 마지막 페이지 확인
# =========================================

if num_pages > 0:

    last_page = reader.pages[-1]

    print("\n[5] 마지막 페이지")
    print("마지막 페이지 번호:", num_pages)
    print("페이지 객체 타입:", type(last_page))


print("\n=== 실습 완료 ===")