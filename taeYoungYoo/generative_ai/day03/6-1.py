import json
import requests


# ============================================================
# 기본 설정
# ============================================================

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "llama3.2"


# ollama 호출 함수
def call_ollama(prompt):
    """
    Prompt를 Ollama에 전달하고
    LLM의 응답 문자열을 반환합니다.
    """
    payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": 'user',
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
    return result['message']['content']


# ============================================================
# 1. Free Text 응답
# ============================================================

def free_text_example():

    print("\n" + "=" * 60)
    print("STEP 1. Free Text 응답")
    print("=" * 60)

    prompt = """
다음 고객 문의를 분석해 주세요.

고객 문의:
배송이 언제 오나요?
"""

    content = call_ollama(prompt)

    print("\n[LLM 응답]")
    print(content)


# ============================================================
# 2. JSON Structured Output
# ============================================================

def json_output_example():

    print("\n" + "=" * 60)
    print("STEP 2. JSON Structured Output")
    print("=" * 60)

    prompt = """
다음 고객 문의를 분석하세요.

고객 문의:
배송이 언제 오나요?

다음 JSON 형식으로 답변하세요.

{
  "intent": "문의 유형",
  "summary": "문의 내용 요약"
}

JSON 객체만 출력하세요.
추가 설명은 하지 마세요.
Markdown Code Fence는 사용하지 마세요.
"""

    content = call_ollama(prompt)

    print("\n[LLM JSON 응답]")
    print(content)

    return content


# ============================================================
# 3. JSON String 확인
# ============================================================

def check_json_type(content):

    print("\n" + "=" * 60)
    print("STEP 3. JSON처럼 보이지만 아직 String")
    print("=" * 60)

    print("\n내용:")
    print(content)

    print("\nPython Type:")
    print(type(content))


# ============================================================
# 4. JSON Parsing
# ============================================================

def parse_json(content):

    print("\n" + "=" * 60)
    print("STEP 4. JSON Parsing")
    print("=" * 60)

    try:
        data = json.loads(content)

        print("\nParsing 성공")

        print("\nParsing 결과:")
        print(data)

        print("\nPython Type:")
        print(type(data))

        return data

    except json.JSONDecodeError as e:

        print("\nParsing 실패")
        print("오류:", e)

        return None


# ============================================================
# 5. Field 접근
# ============================================================

def access_fields(data):

    print("\n" + "=" * 60)
    print("STEP 5. Field 접근")
    print("=" * 60)

    print("문의 유형:", data["intent"])
    print("문의 요약:", data["summary"])


# ============================================================
# 6. 다른 고객 문의 테스트
# ============================================================

def test_customer_inquiry(customer_text):

    print("\n" + "=" * 60)
    print("STEP 6. 다른 고객 문의 테스트")
    print("=" * 60)

    print("\n[고객 문의]")
    print(customer_text)

    prompt = f"""
다음 고객 문의를 분석하세요.

고객 문의:
{customer_text}

다음 JSON 형식으로 답변하세요.

{{
  "intent": "문의 유형",
  "summary": "문의 내용 요약"
}}

JSON 객체만 출력하세요.
추가 설명은 하지 마세요.
Markdown Code Fence는 사용하지 마세요.
"""

    content = call_ollama(prompt)

    print("\n[LLM 응답]")
    print(content)

    try:
        data = json.loads(content)

        print("\n[Parsing 결과]")
        print("intent :", data["intent"])
        print("summary:", data["summary"])

    except json.JSONDecodeError as e:

        print("\nParsing 실패")
        print(e)


# ============================================================
# 7. Mini Challenge
#    priority Field 추가
# ============================================================

def priority_example(customer_text):

    print("\n" + "=" * 60)
    print("STEP 7. Mini Challenge - priority Field 추가")
    print("=" * 60)

    print("\n[고객 문의]")
    print(customer_text)

    prompt = f"""
다음 고객 문의를 분석하세요.

고객 문의:
{customer_text}

다음 JSON 형식으로 답변하세요.

{{
  "intent": "문의 유형",
  "summary": "문의 내용 요약",
  "priority": "우선순위"
}}

priority는 다음 중 하나를 사용하세요.

- 낮음
- 보통
- 높음

JSON 객체만 출력하세요.
추가 설명은 하지 마세요.
Markdown Code Fence는 사용하지 마세요.
"""

    content = call_ollama(prompt)

    print("\n[LLM 응답]")
    print(content)

    try:
        data = json.loads(content)

        print("\n[Field 접근]")

        print("문의 유형 :", data["intent"])
        print("문의 요약 :", data["summary"])
        print("우선순위 :", data["priority"])

    except json.JSONDecodeError as e:

        print("\nParsing 실패")
        print(e)


# ============================================================
# Main
# ============================================================

if __name__ == "__main__":

    # --------------------------------------------------------
    # STEP 1
    # Free Text
    # --------------------------------------------------------

    free_text_example()


    # --------------------------------------------------------
    # STEP 2
    # JSON Structured Output
    # --------------------------------------------------------

    content = json_output_example()


    # --------------------------------------------------------
    # STEP 3
    # JSON 응답은 아직 String
    # --------------------------------------------------------

    check_json_type(content)


    # --------------------------------------------------------
    # STEP 4
    # JSON Parsing
    # --------------------------------------------------------

    data = parse_json(content)


    # --------------------------------------------------------
    # STEP 5
    # Field 접근
    # --------------------------------------------------------

    if data is not None:
        access_fields(data)


    # --------------------------------------------------------
    # STEP 6
    # 다른 질문 테스트
    # --------------------------------------------------------

    test_customer_inquiry(
        "결제를 했는데 계속 결제 실패라고 나옵니다."
    )

    test_customer_inquiry(
        "상품을 받았는데 다른 제품이 왔어요."
    )


    # --------------------------------------------------------
    # STEP 7
    # Mini Challenge
    # priority Field 추가
    # --------------------------------------------------------

    priority_example(
        "배송이 너무 늦어요. 빨리 확인해 주세요."
    )