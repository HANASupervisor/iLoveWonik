import json
import requests

# Ollama 설정
OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "llama3.2"

# 2. 분석할 제품 리뷰
review = """
배송은 빨랐고 디자인도 마음에 듭니다.
하지만 배터리가 너무 빨리 소모되고
제품이 조금 뜨거워지는 문제가 있습니다.
"""

# ============================================================
# 3. Schema
# ============================================================
#
# 업무 목적:
# 제품 리뷰를 분석하여
#
# 1. 감성
# 2. 요약
# 3. 문제점
# 4. 핵심 키워드
#
# 를 구조화된 데이터로 추출합니다.
#
# Schema
#
# sentiment : String
# summary   : String
# issues    : Array
# keywords  : Array
#
# Missing Rule
#
# 단일 정보 없음 → null
# Array 항목 없음 → []

# Structured Output Prompt
prompt = f"""
다음 제품 리뷰를 분석하세요.

[제품 리뷰]

{review}

반드시 다음 JSON 구조로 출력하세요.

{{
  "sentiment": null,
  "summary": null,
  "issues": [],
  "keywords": []
}}

규칙:

1. sentiment는 리뷰의 전체적인 감성입니다.
2. sentiment는 positive, neutral, negative 중 하나입니다.
3. summary는 리뷰 내용을 짧게 요약하세요.
4. issues는 리뷰에서 언급된 문제점 목록입니다.
5. keywords는 리뷰의 핵심 키워드 목록입니다.
6. issues와 keywords는 반드시 JSON Array로 출력하세요.
7. 문제점이 없으면 issues는 []로 출력하세요.
8. 원문에 없는 정보를 추측하지 마세요.
9. 모든 Field를 반드시 출력하세요.
10. 추가 설명을 하지 마세요.
11. Markdown Code Fence를 사용하지 마세요.
12. JSON 객체만 출력하세요.
13. ```json코드 블록이 있을경우 제거하세요.
"""

# JSON Parsing 함수
def parse_json(content):
    """
    LLM의 JSON String을
    Python Dictionary로 변환합니다.
    """

    try:

        data = json.loads(content)

        print("\n=== Parsing ===")
        print("Parsing 성공")

        return data

    except json.JSONDecodeError as e:

        print("\n=== Parsing ===")
        print("Parsing 실패")

        print("메시지 :", e.msg)
        print("Line   :", e.lineno)
        print("Column :", e.colno)

        print("\n[LLM 원본 응답]")
        print(content)

        return None

# ============================================================
# 6. Validation 함수
# ============================================================

def validate_review(data):
    """
    직접 설계한 Schema에 맞춰
    LLM 결과를 Validation합니다.

    Validation 순서

    1. Required Field
    2. Type
    3. Value
    4. Array 내부 Type
    """

    valid = True


    # ========================================================
    # 6-1. Required Field Validation
    # ========================================================

    required_fields = [
        "sentiment",
        "summary",
        "issues",
        "keywords"
    ]

    for field in required_fields:

        if field not in data:

            print(
                f"Validation 실패: "
                f"{field} Field가 없습니다."
            )

            valid = False


    # Required Field가 없으면
    # 이후 data["field"] 접근에서 오류가 날 수 있으므로
    # 여기에서 종료합니다.

    if not valid:
        return False


    # ========================================================
    # 6-2. sentiment Type Validation
    # ========================================================

    if not isinstance(data["sentiment"], str):

        print(
            "Validation 실패: "
            "sentiment는 String이어야 합니다."
        )

        valid = False


    # ========================================================
    # 6-3. summary Type Validation
    # ========================================================

    if not isinstance(data["summary"], str):

        print(
            "Validation 실패: "
            "summary는 String이어야 합니다."
        )

        valid = False


    # ========================================================
    # 6-4. issues Type Validation
    # ========================================================

    if not isinstance(data["issues"], list):

        print(
            "Validation 실패: "
            "issues는 Array여야 합니다."
        )

        valid = False


    # ========================================================
    # 6-5. keywords Type Validation
    # ========================================================

    if not isinstance(data["keywords"], list):

        print(
            "Validation 실패: "
            "keywords는 Array여야 합니다."
        )

        valid = False


    # Type이 잘못되었으면
    # Value Validation에서 오류가 날 수 있으므로 종료

    if not valid:
        return False


    # ========================================================
    # 6-6. sentiment Value Validation
    # ========================================================

    allowed_sentiments = [
        "positive",
        "neutral",
        "negative"
    ]

    if data["sentiment"] not in allowed_sentiments:

        print(
            "Validation 실패: "
            "sentiment는 "
            "positive / neutral / negative 중 "
            "하나여야 합니다."
        )

        valid = False


    # ========================================================
    # 6-7. summary Value Validation
    # ========================================================

    if len(data["summary"].strip()) == 0:

        print(
            "Validation 실패: "
            "summary가 비어 있습니다."
        )

        valid = False


    # ========================================================
    # 6-8. issues 내부 값 Validation
    # ========================================================

    for issue in data["issues"]:

        if not isinstance(issue, str):

            print(
                "Validation 실패: "
                "issues 내부 값은 "
                "String이어야 합니다."
            )

            valid = False


    # ========================================================
    # 6-9. keywords 내부 값 Validation
    # ========================================================

    for keyword in data["keywords"]:

        if not isinstance(keyword, str):

            print(
                "Validation 실패: "
                "keywords 내부 값은 "
                "String이어야 합니다."
            )

            valid = False


    return valid


# ============================================================
# 7. Business Logic
# ============================================================

def process_review(data):
    """
    Validation을 통과한 데이터를
    실제 프로그램에서 사용합니다.
    """

    print("\n" + "=" * 60)
    print("제품 리뷰 분석 결과")
    print("=" * 60)

    print("\n감성:")
    print(data["sentiment"])

    print("\n요약:")
    print(data["summary"])

    print("\n문제점:")

    if len(data["issues"]) == 0:

        print("- 발견된 문제점이 없습니다.")

    else:

        for issue in data["issues"]:
            print("-", issue)

    print("\n핵심 키워드:")

    if len(data["keywords"]) == 0:

        print("- 키워드 없음")

    else:

        for keyword in data["keywords"]:
            print("-", keyword)


    # ========================================================
    # 감성에 따른 처리
    # ========================================================

    print("\n=== Business Logic ===")

    if data["sentiment"] == "negative":

        print(
            "→ 고객 불만 검토 대상으로 등록합니다."
        )

    elif data["sentiment"] == "neutral":

        print(
            "→ 개선사항 검토 대상으로 등록합니다."
        )

    else:

        print(
            "→ 긍정 리뷰로 분류합니다."
        )


    # ========================================================
    # 제품 문제점 확인
    # ========================================================

    if len(data["issues"]) > 0:

        print(
            "→ 제품 개선 이슈가 발견되었습니다."
        )


# ============================================================
# 8. Ollama 호출
# ============================================================

def call_ollama():

    payload = {

        "model": MODEL_NAME,

        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],

        "stream": False
    }


    try:

        print("=" * 60)
        print("Ollama 호출")
        print("=" * 60)

        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=60
        )

        response.raise_for_status()

        result = response.json()

        content = result["message"]["content"]

        print("\n=== LLM Response ===")
        print(content)

        return content


    except requests.RequestException as e:

        print("\nOllama 호출 실패")
        print(e)

        return None


# ============================================================
# 9. Main
# ============================================================

def main():

    print("=" * 60)
    print("Mini 실습 ⑩ — 나만의 Schema 만들기")
    print("=" * 60)

    print("\n[분석할 리뷰]")
    print(review)


    # ========================================================
    # STEP 1
    # Ollama
    # ========================================================

    content = call_ollama()

    if content is None:

        print(
            "\nLLM 호출에 실패하여 "
            "프로그램을 종료합니다."
        )

        return


    # ========================================================
    # STEP 2
    # JSON Parsing
    # ========================================================

    data = parse_json(content)

    if data is None:

        print(
            "\nParsing에 실패하여 "
            "프로그램을 종료합니다."
        )

        return


    # ========================================================
    # STEP 3
    # Validation
    # ========================================================

    print("\n=== Validation ===")

    valid = validate_review(data)

    if not valid:

        print("\nValidation 실패")

        print(
            "데이터가 Schema 규칙을 "
            "만족하지 않습니다."
        )

        return

    print("Validation 성공")


    # ========================================================
    # STEP 4
    # Business Logic
    # ========================================================

    process_review(data)


# ============================================================
# 프로그램 시작
# ============================================================

if __name__ == "__main__":
    main()