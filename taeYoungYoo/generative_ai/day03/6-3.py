import json
import requests


# ============================================================
# 기본 설정
# ============================================================

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "llama3.2"


# ============================================================
# Ollama 호출 함수
# ============================================================

def call_ollama(prompt):
    """
    Prompt를 Ollama에 전달하고
    LLM의 응답 문자열을 반환합니다.
    """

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

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=60
    )

    response.raise_for_status()

    result = response.json()

    return result["message"]["content"]


# ============================================================
# JSON Parsing 함수
# ============================================================

def parse_json(content):
    """
    JSON 문자열을 Python Dictionary로 변환합니다.
    """

    try:
        data = json.loads(content)

        print("\nParsing 성공")

        return data

    except json.JSONDecodeError as e:

        print("\nParsing 실패")
        print("오류:", e)

        print("\n[LLM 원본 응답]")
        print(content)

        return None


# ============================================================
# STEP 1
# 기본 Array 출력
# ============================================================

def step1_array_output():

    print("\n" + "=" * 60)
    print("STEP 1. JSON Array 출력")
    print("=" * 60)

    customer_text = """
배송이 너무 늦어요.
주문한 상품이 아직 도착하지 않았습니다.
배송 상태를 확인해 주세요.
"""

    prompt = f"""
다음 고객 문의를 분석하세요.

[고객 문의]
{customer_text}

다음 JSON 구조로 출력하세요.

{{
  "intent": "문의 유형",
  "summary": "문의 내용 요약",
  "keywords": [
    "핵심 키워드1",
    "핵심 키워드2",
    "핵심 키워드3"
  ]
}}

규칙:
1. intent는 문의 유형입니다.
2. summary는 문의 내용을 짧게 요약합니다.
3. keywords는 반드시 JSON Array로 작성하세요.
4. 핵심 키워드를 3개 추출하세요.
5. 모든 Field를 반드시 출력하세요.
6. 추가 설명을 하지 마세요.
7. Markdown Code Fence를 사용하지 마세요.
8. JSON 객체만 출력하세요.
"""

    content = call_ollama(prompt)

    print("\n[고객 문의]")
    print(customer_text)

    print("\n[LLM 응답]")
    print(content)

    return content


# ============================================================
# STEP 2
# JSON Parsing
# ============================================================

def step2_parsing(content):

    print("\n" + "=" * 60)
    print("STEP 2. JSON Parsing")
    print("=" * 60)

    print("\nParsing 전 Type:")
    print(type(content))

    data = parse_json(content)

    if data is None:
        return None

    print("\nParsing 후 Type:")
    print(type(data))

    print("\nParsing 결과:")
    print(data)

    return data


# ============================================================
# STEP 3
# Array → Python List 확인
# ============================================================

def step3_check_array(data):

    print("\n" + "=" * 60)
    print("STEP 3. JSON Array → Python List")
    print("=" * 60)

    keywords = data["keywords"]

    print("\nkeywords:")
    print(keywords)

    print("\nkeywords의 Python Type:")
    print(type(keywords))

    print("\nField별 Type:")

    print(
        "intent   :",
        data["intent"],
        "/",
        type(data["intent"])
    )

    print(
        "summary  :",
        data["summary"],
        "/",
        type(data["summary"])
    )

    print(
        "keywords :",
        data["keywords"],
        "/",
        type(data["keywords"])
    )


# ============================================================
# STEP 4
# Array Index 접근
# ============================================================

def step4_index_access(data):

    print("\n" + "=" * 60)
    print("STEP 4. Array Index 접근")
    print("=" * 60)

    keywords = data["keywords"]

    print("\n전체 keywords:")
    print(keywords)

    print("\n첫 번째 keyword:")
    print(keywords[0])

    print("\n두 번째 keyword:")
    print(keywords[1])

    print("\n세 번째 keyword:")
    print(keywords[2])


# ============================================================
# STEP 5
# 반복문으로 Array 처리
# ============================================================

def step5_loop(data):

    print("\n" + "=" * 60)
    print("STEP 5. 반복문으로 Array 처리")
    print("=" * 60)

    print("\n핵심 키워드:")

    for keyword in data["keywords"]:
        print("-", keyword)


# ============================================================
# STEP 6
# 다른 고객 문의 테스트
# ============================================================

def step6_test_customer(customer_text):

    print("\n" + "=" * 60)
    print("STEP 6. 다른 고객 문의 테스트")
    print("=" * 60)

    prompt = f"""
다음 고객 문의를 분석하세요.

[고객 문의]
{customer_text}

다음 JSON 구조로 출력하세요.

{{
  "intent": "문의 유형",
  "summary": "문의 내용 요약",
  "keywords": [
    "핵심 키워드1",
    "핵심 키워드2",
    "핵심 키워드3"
  ]
}}

규칙:
- keywords는 반드시 JSON Array로 작성하세요.
- 핵심 키워드를 정확히 3개 추출하세요.
- 모든 Field를 반드시 출력하세요.
- 추가 설명을 하지 마세요.
- Markdown Code Fence를 사용하지 마세요.
- JSON 객체만 출력하세요.
"""

    content = call_ollama(prompt)

    print("\n[고객 문의]")
    print(customer_text)

    print("\n[LLM 응답]")
    print(content)

    data = parse_json(content)

    if data is None:
        return

    print("\n[분석 결과]")
    print("문의 유형 :", data["intent"])
    print("문의 요약 :", data["summary"])

    print("키워드:")

    for keyword in data["keywords"]:
        print("-", keyword)


# ============================================================
# STEP 7
# Array 개수를 5개로 변경
# ============================================================

def step7_five_keywords():

    print("\n" + "=" * 60)
    print("STEP 7. Array 개수 변경 - 3개 → 5개")
    print("=" * 60)

    customer_text = """
오늘 상품을 받았는데 색상이 다르고
제품도 파손되어 있습니다.
교환하고 싶습니다.
"""

    prompt = f"""
다음 고객 문의를 분석하세요.

[고객 문의]
{customer_text}

다음 JSON 구조로 출력하세요.

{{
  "intent": "문의 유형",
  "summary": "문의 내용 요약",
  "keywords": []
}}

규칙:
- keywords는 반드시 JSON Array로 작성하세요.
- 핵심 키워드를 정확히 5개 추출하세요.
- 모든 Field를 반드시 출력하세요.
- 추가 설명을 하지 마세요.
- Markdown Code Fence를 사용하지 마세요.
- JSON 객체만 출력하세요.
"""

    content = call_ollama(prompt)

    print("\n[LLM 응답]")
    print(content)

    data = parse_json(content)

    if data is None:
        return

    print("\nkeywords:")
    print(data["keywords"])

    print("\nkeyword 개수:")
    print(len(data["keywords"]))

    print("\n반복문 출력:")

    for keyword in data["keywords"]:
        print("-", keyword)


# ============================================================
# STEP 8
# Mini Challenge ①
# 추천 항목 Array
# ============================================================

def step8_recommendation_array():

    print("\n" + "=" * 60)
    print("STEP 8. Mini Challenge ① - 추천 항목 Array")
    print("=" * 60)

    prompt = """
Python을 처음 공부하는 사람에게
학습해야 할 주제를 추천하세요.

다음 JSON 구조로 출력하세요.

{
  "topic": "Python",
  "recommendations": [
    "추천 항목1",
    "추천 항목2",
    "추천 항목3"
  ]
}

규칙:
- recommendations는 반드시 JSON Array입니다.
- 추천 항목을 정확히 3개 출력하세요.
- 추가 설명을 하지 마세요.
- Markdown Code Fence를 사용하지 마세요.
- JSON 객체만 출력하세요.
"""

    content = call_ollama(prompt)

    print("\n[LLM 응답]")
    print(content)

    data = parse_json(content)

    if data is None:
        return

    print("\nTopic:")
    print(data["topic"])

    print("\n추천 학습 항목:")

    for item in data["recommendations"]:
        print("-", item)


# ============================================================
# STEP 9
# Mini Challenge ②
# Array Field 두 개 사용
# ============================================================

def step9_two_arrays():

    print("\n" + "=" * 60)
    print("STEP 9. Mini Challenge ② - Array Field 두 개")
    print("=" * 60)

    customer_text = """
배송이 너무 늦습니다.
상품이 아직 도착하지 않았습니다.
배송 상태와 예상 도착일을 확인해 주세요.
"""

    prompt = f"""
다음 고객 문의를 분석하세요.

[고객 문의]
{customer_text}

다음 JSON 구조로 출력하세요.

{{
  "intent": "문의 유형",
  "keywords": [],
  "actions": []
}}

규칙:
- intent는 문의 유형입니다.
- keywords는 핵심 키워드 Array입니다.
- keywords를 3개 출력하세요.
- actions는 필요한 처리 방법 Array입니다.
- actions를 2개 출력하세요.
- keywords와 actions는 반드시 JSON Array입니다.
- 모든 Field를 반드시 출력하세요.
- 추가 설명을 하지 마세요.
- Markdown Code Fence를 사용하지 마세요.
- JSON 객체만 출력하세요.
"""

    content = call_ollama(prompt)

    print("\n[LLM 응답]")
    print(content)

    data = parse_json(content)

    if data is None:
        return

    print("\n문의 유형:")
    print(data["intent"])

    print("\n키워드:")

    for keyword in data["keywords"]:
        print("-", keyword)

    print("\n처리 방법:")

    for action in data["actions"]:
        print("-", action)


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    # --------------------------------------------------------
    # STEP 1
    # 기본 JSON Array 출력
    # --------------------------------------------------------

    content = step1_array_output()


    # --------------------------------------------------------
    # STEP 2
    # JSON Parsing
    # --------------------------------------------------------

    data = step2_parsing(content)


    if data is not None:

        # ----------------------------------------------------
        # STEP 3
        # JSON Array → Python List
        # ----------------------------------------------------

        step3_check_array(data)


        # ----------------------------------------------------
        # STEP 4
        # Index 접근
        # ----------------------------------------------------

        step4_index_access(data)


        # ----------------------------------------------------
        # STEP 5
        # 반복문
        # ----------------------------------------------------

        step5_loop(data)


    # --------------------------------------------------------
    # STEP 6-1
    # 결제 문의
    # --------------------------------------------------------

    step6_test_customer(
        """
카드로 결제했는데 결제가 두 번 된 것 같습니다.
결제 내역과 환불 가능 여부를 확인해 주세요.
"""
    )


    # --------------------------------------------------------
    # STEP 6-2
    # 교환 문의
    # --------------------------------------------------------

    step6_test_customer(
        """
오늘 상품을 받았는데 색상이 다르고
제품도 파손되어 있습니다.
교환하고 싶습니다.
"""
    )


    # --------------------------------------------------------
    # STEP 7
    # 키워드 개수 3 → 5
    # --------------------------------------------------------

    step7_five_keywords()


    # --------------------------------------------------------
    # STEP 8
    # Mini Challenge ①
    # 추천 Array
    # --------------------------------------------------------

    step8_recommendation_array()


    # --------------------------------------------------------
    # STEP 9
    # Mini Challenge ②
    # Array 두 개
    # --------------------------------------------------------

    step9_two_arrays()