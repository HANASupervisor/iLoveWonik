import json


# ============================================================
# 공통 함수
# JSON Parsing을 시도하고 결과를 출력
# ============================================================

def try_parsing(title, json_string):

    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)

    print("\n[입력 데이터]")
    print(json_string)

    try:
        data = json.loads(json_string)

        print("\n[Parsing 성공]")
        print(data)

        print("\nPython Type:")
        print(type(data))

        return data

    except json.JSONDecodeError as e:

        print("\n[Parsing 실패]")

        print("메시지   :", e.msg)
        print("Line     :", e.lineno)
        print("Column   :", e.colno)
        print("Position :", e.pos)

        return None


# ============================================================
# STEP 1
# 정상 JSON
# ============================================================

def step1_normal_json():

    json_string = '''
{
  "name": "김민수",
  "company": "ABC Tech",
  "job": "AI Engineer"
}
'''

    try_parsing(
        "STEP 1. 정상 JSON",
        json_string
    )


# ============================================================
# STEP 2
# Error ① 작은따옴표 사용
# ============================================================

def step2_single_quote():

    json_string = """
{
  'name': '김민수',
  'company': 'ABC Tech',
  'job': 'AI Engineer'
}
"""

    try_parsing(
        "STEP 2. Error ① 작은따옴표 사용",
        json_string
    )


# ============================================================
# STEP 3
# Error ② 콤마 누락
# ============================================================

def step3_missing_comma():

    json_string = '''
{
  "name": "김민수"
  "company": "ABC Tech",
  "job": "AI Engineer"
}
'''

    try_parsing(
        "STEP 3. Error ② 콤마 누락",
        json_string
    )


# ============================================================
# STEP 4
# Error ③ 마지막 불필요한 콤마
# ============================================================

def step4_trailing_comma():

    json_string = '''
{
  "name": "김민수",
  "company": "ABC Tech",
  "job": "AI Engineer",
}
'''

    try_parsing(
        "STEP 4. Error ③ 마지막 불필요한 콤마",
        json_string
    )


# ============================================================
# STEP 5
# Error ④ 닫는 중괄호 누락
# ============================================================

def step5_missing_brace():

    json_string = '''
{
  "name": "김민수",
  "company": "ABC Tech",
  "job": "AI Engineer"
'''

    try_parsing(
        "STEP 5. Error ④ 닫는 중괄호 누락",
        json_string
    )


# ============================================================
# STEP 6
# Error ⑤ Array 대괄호 누락
# ============================================================

def step6_missing_array_bracket():

    json_string = '''
{
  "skills": [
    "Python",
    "PyTorch"
}
'''

    try_parsing(
        "STEP 6. Error ⑤ Array 대괄호 누락",
        json_string
    )


# ============================================================
# STEP 7
# Error ⑥ JSON 내부에 주석 사용
# ============================================================

def step7_json_comment():

    json_string = '''
{
  "name": "김민수",
  // 회사 정보
  "company": "ABC Tech"
}
'''

    try_parsing(
        "STEP 7. Error ⑥ JSON 내부 주석",
        json_string
    )


# ============================================================
# STEP 8
# Error ⑦ JSON 앞뒤에 설명 추가
# ============================================================

def step8_extra_text():

    content = '''
요청하신 결과입니다.

{
  "name": "김민수",
  "company": "ABC Tech",
  "job": "AI Engineer"
}
'''

    try_parsing(
        "STEP 8. Error ⑦ JSON 앞에 추가 설명",
        content
    )


# ============================================================
# STEP 9
# Error ⑧ Markdown Code Fence
# ============================================================

def step9_markdown_code_fence():

    content = '''```json
{
  "name": "김민수",
  "company": "ABC Tech"
}
```'''

    try_parsing(
        "STEP 9. Error ⑧ Markdown Code Fence",
        content
    )


# ============================================================
# STEP 10
# 오류 수정
# ============================================================

def step10_fix_json():

    print("\n" + "=" * 70)
    print("STEP 10. 오류 수정 전 → 수정 후")
    print("=" * 70)

    # --------------------------------------------------------
    # 잘못된 JSON
    # --------------------------------------------------------

    wrong_json = """
{
  'name': '김민수',
  'company': 'ABC Tech'
}
"""

    print("\n[수정 전]")

    try_parsing(
        "잘못된 JSON",
        wrong_json
    )

    # --------------------------------------------------------
    # 수정된 JSON
    # --------------------------------------------------------

    correct_json = '''
{
  "name": "김민수",
  "company": "ABC Tech"
}
'''

    print("\n[수정 후]")

    try_parsing(
        "수정된 JSON",
        correct_json
    )


# ============================================================
# STEP 11
# Parsing Error와 Validation Error 비교
# ============================================================

def step11_parsing_vs_validation():

    print("\n" + "=" * 70)
    print("STEP 11. Parsing Error vs Validation Error")
    print("=" * 70)

    # --------------------------------------------------------
    # Case 1
    # Parsing Error
    # --------------------------------------------------------

    parsing_error_json = """
{
  'age': 25
}
"""

    print("\n[Case 1 — Parsing Error]")

    data = try_parsing(
        "JSON 문법 오류",
        parsing_error_json
    )

    if data is None:
        print(
            "\n→ JSON 문법 자체가 잘못되어 "
            "Python Dictionary로 변환할 수 없습니다."
        )

    # --------------------------------------------------------
    # Case 2
    # Parsing은 성공하지만 값이 잘못된 경우
    # --------------------------------------------------------

    validation_error_json = '''
{
  "age": -25
}
'''

    print("\n[Case 2 — Validation 문제]")

    data = try_parsing(
        "JSON 문법은 정상",
        validation_error_json
    )

    if data is not None:

        print("\nParsing에는 성공했습니다.")

        if data["age"] < 0:
            print(
                "하지만 Validation 실패:"
                " 나이는 0 이상이어야 합니다."
            )


# ============================================================
# STEP 12
# Mini Challenge ①
# 콤마 누락 찾기
# ============================================================

def challenge1():

    json_string = '''
{
  "company": "ABC Tech"
  "position": "AI Engineer",
  "skills": ["Python", "PyTorch"]
}
'''

    try_parsing(
        "Mini Challenge ① — 오류 찾기",
        json_string
    )


# ============================================================
# STEP 13
# Mini Challenge ②
# 오류 두 개 찾기
# ============================================================

def challenge2():

    json_string = """
{
  'company': 'ABC Tech',
  "position": "AI Engineer",
  "skills": ["Python", "PyTorch"],
}
"""

    try_parsing(
        "Mini Challenge ② — 오류가 몇 개일까?",
        json_string
    )


step7_json_comment()