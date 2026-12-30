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
    LLM이 반환한 JSON 문자열을
    Python Dictionary로 변환합니다.
    """

    try:
        data = json.loads(content)
        return data

    except json.JSONDecodeError as e:
        print("\n[Parsing 실패]")
        print("오류:", e)

        print("\n[LLM 원본 응답]")
        print(content)

        return None


# ============================================================
# STEP 1
# 기존 Field 사용
# intent + summary
# ============================================================

def step1_basic_fields():

    print("\n" + "=" * 60)
    print("STEP 1. 기존 Field 확인")
    print("=" * 60)

    prompt = """
다음 고객 문의를 분석하세요.

고객 문의:
배송이 언제 오나요?

다음 JSON 구조로 출력하세요.

{
  "intent": "문의 유형",
  "summary": "문의 내용 요약"
}

규칙:
- 모든 Field를 반드시 출력하세요.
- 추가 설명을 하지 마세요.
- Markdown Code Fence를 사용하지 마세요.
- JSON 객체만 출력하세요.
"""

    content = call_ollama(prompt)

    print("\n[LLM 응답]")
    print(content)

    data = parse_json(content)

    if data is not None:
        print("\n[Field 확인]")
        print("intent :", data["intent"])
        print("summary:", data["summary"])


# ============================================================
# STEP 2
# priority Field 추가
# ============================================================

def step2_add_priority():

    print("\n" + "=" * 60)
    print("STEP 2. priority Field 추가")
    print("=" * 60)

    prompt = """
다음 고객 문의를 분석하세요.

고객 문의:
배송이 언제 오나요?

다음 JSON 구조로 출력하세요.

{
  "intent": "문의 유형",
  "summary": "문의 내용 요약",
  "priority": "문의 우선순위"
}

규칙:
- intent는 문의 유형입니다.
- summary는 문의 내용을 짧게 요약합니다.
- priority는 low, medium, high 중 하나입니다.
- 모든 Field를 반드시 출력하세요.
- 추가 설명을 하지 마세요.
- Markdown Code Fence를 사용하지 마세요.
- JSON 객체만 출력하세요.
"""

    content = call_ollama(prompt)

    print("\n[LLM 응답]")
    print(content)

    data = parse_json(content)

    if data is not None:
        print("\n[Field 확인]")
        print("intent   :", data["intent"])
        print("summary  :", data["summary"])
        print("priority :", data["priority"])


# ============================================================
# STEP 3
# Field Name 변경
#
# intent  → category
# summary → description
# ============================================================

def step3_change_field_names():

    print("\n" + "=" * 60)
    print("STEP 3. Field Name 변경")
    print("=" * 60)

    prompt = """
다음 고객 문의를 분석하세요.

고객 문의:
배송이 언제 오나요?

다음 JSON 구조로 출력하세요.

{
  "category": "문의 유형",
  "description": "문의 내용 요약",
  "priority": "문의 우선순위"
}

규칙:
- category는 문의 유형입니다.
- description은 문의 내용을 짧게 요약합니다.
- priority는 low, medium, high 중 하나입니다.
- 모든 Field를 반드시 출력하세요.
- 추가 설명을 하지 마세요.
- Markdown Code Fence를 사용하지 마세요.
- JSON 객체만 출력하세요.
"""

    content = call_ollama(prompt)

    print("\n[LLM 응답]")
    print(content)

    data = parse_json(content)

    if data is not None:
        print("\n[변경된 Field 확인]")
        print("category    :", data["category"])
        print("description :", data["description"])
        print("priority    :", data["priority"])


# ============================================================
# STEP 4
# Field 역할 구체화
#
# needs_agent 추가
# ============================================================

def step4_detailed_fields():

    print("\n" + "=" * 60)
    print("STEP 4. 더 구체적인 Field 설계")
    print("=" * 60)

    customer_text = """
결제를 했는데 계속 결제 실패라고 나옵니다.
빨리 확인해 주세요.
"""

    prompt = f"""
다음 고객 문의를 분석하세요.

[고객 문의]
{customer_text}

다음 JSON 구조로 출력하세요.

{{
  "intent": "문의 유형",
  "summary": "문의 내용 요약",
  "priority": "low/medium/high",
  "needs_agent": true
}}

규칙:
- intent는 문의 유형입니다.
- summary는 문의 내용을 짧게 요약합니다.
- priority는 low, medium, high 중 하나입니다.
- needs_agent는 상담원 연결이 필요하면 true,
  필요하지 않으면 false입니다.
- needs_agent는 문자열이 아니라 JSON Boolean을 사용하세요.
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

    if data is not None:
        print("\n[Field 확인]")
        print("intent      :", data["intent"])
        print("summary     :", data["summary"])
        print("priority    :", data["priority"])
        print("needs_agent :", data["needs_agent"])

        print("\n[Python Type 확인]")
        print("intent      :", type(data["intent"]))
        print("summary     :", type(data["summary"]))
        print("priority    :", type(data["priority"]))
        print("needs_agent :", type(data["needs_agent"]))


# ============================================================
# STEP 5
# 질문만 변경
# JSON 구조는 동일하게 유지
# ============================================================

def step5_change_question(customer_text):

    print("\n" + "=" * 60)
    print("STEP 5. 질문만 변경")
    print("=" * 60)

    prompt = f"""
다음 고객 문의를 분석하세요.

[고객 문의]
{customer_text}

다음 JSON 구조로 출력하세요.

{{
  "intent": "문의 유형",
  "summary": "문의 내용 요약",
  "priority": "low/medium/high",
  "needs_agent": false
}}

규칙:
- intent는 문의 유형입니다.
- summary는 문의 내용을 짧게 요약합니다.
- priority는 low, medium, high 중 하나입니다.
- needs_agent는 상담원 연결 필요 여부입니다.
- needs_agent는 true 또는 false를 사용하세요.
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

    if data is not None:
        print("\n[구조 확인]")
        print("intent      :", data["intent"])
        print("summary     :", data["summary"])
        print("priority    :", data["priority"])
        print("needs_agent :", data["needs_agent"])


# ============================================================
# STEP 6
# Python에서 Field 접근
# ============================================================

def step6_field_access():

    print("\n" + "=" * 60)
    print("STEP 6. Python에서 Field 접근")
    print("=" * 60)

    customer_text = """
상품이 파손되어 왔어요.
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
  "priority": "low/medium/high",
  "needs_agent": true
}}

규칙:
- priority는 low, medium, high 중 하나입니다.
- needs_agent는 true 또는 false입니다.
- 모든 Field를 반드시 출력하세요.
- JSON 객체만 출력하세요.
- 추가 설명을 하지 마세요.
- Markdown Code Fence를 사용하지 마세요.
"""

    content = call_ollama(prompt)

    data = parse_json(content)

    if data is None:
        return

    print("\n[LLM 응답]")
    print(content)

    print("\n[Python Field 접근]")
    print("문의 유형   :", data["intent"])
    print("문의 요약   :", data["summary"])
    print("우선순위    :", data["priority"])
    print("상담원 연결 :", data["needs_agent"])


# ============================================================
# STEP 7
# Field Name 변경이 기존 코드에 미치는 영향
# ============================================================

def step7_field_name_contract():

    print("\n" + "=" * 60)
    print("STEP 7. Field Name도 프로그램의 약속")
    print("=" * 60)

    json_string = '''
{
  "category": "배송문의",
  "description": "상품 도착 일정 문의",
  "priority": "medium"
}
'''

    data = json.loads(json_string)

    print("\n[현재 JSON]")
    print(json_string)

    print("[현재 Field]")
    print(data.keys())

    print("\n기존 코드 실행:")
    print('data["intent"]')

    try:
        print(data["intent"])

    except KeyError as e:
        print("KeyError 발생:", e)

    print("\n변경된 Field Name 사용:")
    print('data["category"]')

    print("결과:", data["category"])


# ============================================================
# STEP 8
# 나만의 Field
# 고객 리뷰 분석 예제
# ============================================================

def step8_custom_fields():

    print("\n" + "=" * 60)
    print("STEP 8. 나만의 Field 만들기")
    print("=" * 60)

    review = """
배송은 빨랐지만 제품에 흠집이 있습니다.
디자인은 마음에 들지만 교환하고 싶습니다.
"""

    prompt = f"""
다음 고객 리뷰를 분석하세요.

[고객 리뷰]
{review}

다음 JSON 구조로 출력하세요.

{{
  "sentiment": "positive/neutral/negative",
  "summary": "리뷰 요약",
  "rating": 1,
  "keywords": []
}}

규칙:
- sentiment는 positive, neutral, negative 중 하나입니다.
- summary는 리뷰 내용을 짧게 요약합니다.
- rating은 1부터 5 사이의 정수입니다.
- keywords는 핵심 키워드 목록입니다.
- keywords는 JSON Array로 출력하세요.
- 모든 Field를 반드시 출력하세요.
- 추가 설명을 하지 마세요.
- Markdown Code Fence를 사용하지 마세요.
- JSON 객체만 출력하세요.
"""

    content = call_ollama(prompt)

    print("\n[고객 리뷰]")
    print(review)

    print("\n[LLM 응답]")
    print(content)

    data = parse_json(content)

    if data is not None:
        print("\n[Field 접근]")
        print("감성     :", data["sentiment"])
        print("요약     :", data["summary"])
        print("평점     :", data["rating"])
        print("키워드   :", data["keywords"])


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    # STEP 1
    # 기존 intent / summary
    step1_basic_fields()

    # STEP 2
    # priority 추가
    step2_add_priority()

    # STEP 3
    # intent → category
    # summary → description
    step3_change_field_names()

    # STEP 4
    # needs_agent 추가
    step4_detailed_fields()

    # STEP 5-1
    # 파손 / 교환 문의
    step5_change_question(
        """
상품이 파손되어 왔어요.
교환하고 싶습니다.
"""
    )

    # STEP 5-2
    # 칭찬 문의
    step5_change_question(
        """
        상담원분이 정말 친절했습니다.
        감사합니다.
        """
    )

    # STEP 6
    # Python Field 접근
    step6_field_access()

    # STEP 7
    # Field Name 변경 → KeyError 확인
    step7_field_name_contract()

    # STEP 8
    # 나만의 Field
    step8_custom_fields()