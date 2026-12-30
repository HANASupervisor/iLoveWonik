import json
import requests

# 기본 설정
OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "llama3.2"

# Ollama 호출 함수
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


# JSON Parsing 함수
def parse_json(content):
    """
    JSON 문자열을 Python 객체로 변환합니다.
    Parsing 실패 시 None을 반환합니다.
    """
    try:
        data = json.loads(content)
        print("Parsing 성공")
        return data
    except json.JSONDecodeError as e:
        print('Parsing 실패')
        print('오류:', e)
        return None


# Step 1
# JSON String 준비
def step1_json_string():

    print("\n" + "=" * 60)
    print("STEP 1. JSON String 준비")
    print("=" * 60)

    json_string = '''
{
  "company": "ABC Tech",
  "position": "AI Engineer",
  "location": "서울",
  "skills": ["Python", "PyTorch"]
}
'''

    print("\n[JSON처럼 보이는 문자열]")
    print(json_string)

    return json_string


# ============================================================
# STEP 2
# Parsing 전 데이터 Type 확인
# ============================================================

def step2_check_type(json_string):

    print("\n" + "=" * 60)
    print("STEP 2. Parsing 전 Type 확인")
    print("=" * 60)

    print("\n데이터:")
    print(json_string)

    print("\nPython Type:")
    print(type(json_string))

    print(
        "\nJSON처럼 보이지만 "
        "현재 Python에서는 문자열(str)입니다."
    )


# ============================================================
# STEP 3
# String에서 바로 Field 접근 시도
# ============================================================

def step3_wrong_field_access(json_string):

    print("\n" + "=" * 60)
    print("STEP 3. String에서 Field 접근 시도")
    print("=" * 60)

    print('\n실행하려는 코드:')
    print('json_string["company"]')

    try:
        print(json_string["company"])

    except TypeError as e:

        print("\n오류 발생")
        print(e)

        print(
            "\n이유: json_string은 "
            "Dictionary가 아니라 String입니다."
        )


# ============================================================
# STEP 4
# json.loads()로 Parsing
# ============================================================

def step4_json_parsing(json_string):

    print("\n" + "=" * 60)
    print("STEP 4. json.loads()로 Parsing")
    print("=" * 60)

    data = json.loads(json_string)

    print("\n[Parsing 결과]")
    print(data)

    return data


# ============================================================
# STEP 5
# Parsing 전후 Type 비교
# ============================================================

def step5_compare_types(json_string, data):

    print("\n" + "=" * 60)
    print("STEP 5. Parsing 전후 Type 비교")
    print("=" * 60)

    print(
        "Parsing 전:",
        type(json_string)
    )

    print(
        "Parsing 후:",
        type(data)
    )

    print("\n변환 관계:")

    print(
        """
JSON String
<class 'str'>
      ↓
 json.loads()
      ↓
Python Dictionary
<class 'dict'>
"""
    )


# ============================================================
# STEP 6
# Field 값 가져오기
# ============================================================

def step6_access_fields(data):

    print("\n" + "=" * 60)
    print("STEP 6. Field 값 가져오기")
    print("=" * 60)

    print("회사   :", data["company"])
    print("직무   :", data["position"])
    print("근무지 :", data["location"])
    print("기술   :", data["skills"])


# ============================================================
# STEP 7
# Array → Python List
# ============================================================

def step7_array_to_list(data):

    print("\n" + "=" * 60)
    print("STEP 7. JSON Array → Python List")
    print("=" * 60)

    skills = data["skills"]

    print("\nskills:")
    print(skills)

    print("\nPython Type:")
    print(type(skills))

    print("\n각 기술 출력:")

    for skill in skills:
        print("-", skill)


# ============================================================
# STEP 8
# JSON null → Python None
# ============================================================

def step8_null_to_none():

    print("\n" + "=" * 60)
    print("STEP 8. JSON null → Python None")
    print("=" * 60)

    json_string = '''
{
  "company": "ABC Tech",
  "position": "AI Engineer",
  "location": null,
  "skills": ["Python", "PyTorch"]
}
'''

    print("\n[JSON String]")
    print(json_string)

    data = json.loads(json_string)

    print("\n[Parsing 결과]")
    print(data)

    print("\nlocation 값:")
    print(data["location"])

    print("\nlocation Type:")
    print(type(data["location"]))


# ============================================================
# STEP 9
# None 조건 처리
# ============================================================

def step9_handle_none():

    print("\n" + "=" * 60)
    print("STEP 9. None 조건 처리")
    print("=" * 60)

    json_string = '''
{
  "company": "ABC Tech",
  "position": "AI Engineer",
  "location": null,
  "skills": ["Python", "PyTorch"]
}
'''

    data = json.loads(json_string)

    if data["location"] is None:
        print("근무지 정보가 없습니다.")

    else:
        print(
            "근무지:",
            data["location"]
        )


# ============================================================
# STEP 10
# 실제 Ollama 응답
# ============================================================

def step10_ollama():

    print("\n" + "=" * 60)
    print("STEP 10. Ollama Structured Output")
    print("=" * 60)

    text = """
ABC Tech는 AI Engineer를 모집합니다.
근무지는 서울이며,
Python과 PyTorch 경험이 필요합니다.
"""

    prompt = f"""
다음 채용 공고에서 정보를 추출하세요.

[채용 공고]
{text}

반드시 다음 JSON 구조로 출력하세요.

{{
  "company": null,
  "position": null,
  "location": null,
  "skills": []
}}

규칙:
1. 문장에 명시된 정보만 사용하세요.
2. 정보가 없으면 null을 사용하세요.
3. skills는 반드시 JSON Array로 출력하세요.
4. 없는 정보를 추측하지 마세요.
5. 모든 Field를 반드시 출력하세요.
6. 추가 설명을 하지 마세요.
7. Markdown Code Fence를 사용하지 마세요.
8. JSON 객체만 출력하세요.
"""

    content = call_ollama(prompt)

    print("\n[채용 공고]")
    print(text)

    print("\n[Ollama 원본 응답]")
    print(content)

    return content


# ============================================================
# STEP 11
# Ollama 결과 Type 확인
# ============================================================

def step11_ollama_type(content):

    print("\n" + "=" * 60)
    print("STEP 11. Ollama 응답 Type 확인")
    print("=" * 60)

    print("\nOllama 응답:")
    print(content)

    print("\nPython Type:")
    print(type(content))

    print(
        "\nJSON처럼 보이더라도 "
        "아직 Python에서는 String입니다."
    )


# ============================================================
# STEP 12
# Ollama 응답 Parsing
# ============================================================

def step12_parse_ollama(content):

    print("\n" + "=" * 60)
    print("STEP 12. Ollama 응답 Parsing")
    print("=" * 60)

    try:

        data = json.loads(content)

        print("\nParsing 성공")

        print("\nParsing 전:")
        print(type(content))

        print("\nParsing 후:")
        print(type(data))

        print("\nDictionary:")
        print(data)

        return data

    except json.JSONDecodeError as e:

        print("\nParsing 실패")

        print("오류:", e)

        print("\nLLM 원본 응답:")
        print(content)

        return None


# ============================================================
# STEP 13
# Parsing 결과 활용
# ============================================================

def step13_use_data(data):

    print("\n" + "=" * 60)
    print("STEP 13. Parsing 결과 활용")
    print("=" * 60)

    print("\n[채용 정보]")

    print("회사   :", data["company"])
    print("직무   :", data["position"])
    print("근무지 :", data["location"])

    print("\n필요 기술:")

    for skill in data["skills"]:
        print("-", skill)


# ============================================================
# STEP 14
# 간단한 Business Logic
# ============================================================

def step14_business_logic(data):

    print("\n" + "=" * 60)
    print("STEP 14. Business Logic 연결")
    print("=" * 60)

    # Python 기술 확인
    if "Python" in data["skills"]:
        print(
            "✓ Python 역량이 필요한 "
            "채용 공고입니다."
        )

    # PyTorch 기술 확인
    if "PyTorch" in data["skills"]:
        print(
            "✓ PyTorch 경험이 필요한 "
            "채용 공고입니다."
        )

    # 근무 지역 확인
    if data["location"] == "서울":
        print(
            "✓ 서울 지역 채용 공고입니다."
        )

    elif data["location"] is None:
        print(
            "✓ 근무 지역 정보가 없습니다."
        )


# ============================================================
# STEP 15
# 일부러 Parsing Error 만들기
# ============================================================

def step15_parsing_error():

    print("\n" + "=" * 60)
    print("STEP 15. 일부러 Parsing Error 만들기")
    print("=" * 60)

    # JSON에서는 문자열과 Key에
    # 큰따옴표(")를 사용해야 합니다.
    #
    # 아래 예제는 의도적으로
    # 작은따옴표(')를 사용했습니다.

    wrong_json = """
{
  'name': '김민수',
  'age': 25
}
"""

    print("\n[잘못된 JSON]")
    print(wrong_json)

    try:

        data = json.loads(wrong_json)

        print(data)

    except json.JSONDecodeError as e:

        print("\nParsing Error 발생")

        print("오류 메시지:")
        print(e)


# ============================================================
# STEP 16
# try-except 안전한 Parsing
# ============================================================

def step16_safe_parsing():

    print("\n" + "=" * 60)
    print("STEP 16. try-except 안전한 Parsing")
    print("=" * 60)

    normal_json = '''
{
  "company": "ABC Tech",
  "position": "AI Engineer",
  "location": "서울",
  "skills": ["Python", "PyTorch"]
}
'''

    try:

        data = json.loads(normal_json)

        print("\nParsing 성공")

        print(data)

    except json.JSONDecodeError as e:

        print("\nParsing 실패")

        print(e)


# ============================================================
# STEP 17
# Mini Challenge
# 고객 문의 JSON Parsing
# ============================================================

def step17_challenge():

    print("\n" + "=" * 60)
    print("STEP 17. Mini Challenge")
    print("=" * 60)

    json_string = '''
{
  "intent": "배송문의",
  "summary": "상품 배송 지연 문의",
  "priority": "high",
  "keywords": [
    "배송",
    "지연",
    "도착"
  ]
}
'''

    print("\n[JSON String]")
    print(json_string)

    # Parsing
    data = json.loads(json_string)

    print("\n[Parsing 결과]")

    print(
        "문의 유형:",
        data["intent"]
    )

    print(
        "요약:",
        data["summary"]
    )

    print(
        "우선순위:",
        data["priority"]
    )

    print("\n키워드:")

    for keyword in data["keywords"]:
        print("-", keyword)


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    # --------------------------------------------------------
    # STEP 1
    # JSON String 준비
    # --------------------------------------------------------

    json_string = step1_json_string()


    # --------------------------------------------------------
    # STEP 2
    # String Type 확인
    # --------------------------------------------------------

    step2_check_type(json_string)


    # --------------------------------------------------------
    # STEP 3
    # String에서 Field 접근 시도
    # --------------------------------------------------------

    step3_wrong_field_access(
        json_string
    )


    # --------------------------------------------------------
    # STEP 4
    # JSON Parsing
    # --------------------------------------------------------

    data = step4_json_parsing(
        json_string
    )


    # --------------------------------------------------------
    # STEP 5
    # Parsing 전후 Type
    # --------------------------------------------------------

    step5_compare_types(
        json_string,
        data
    )


    # --------------------------------------------------------
    # STEP 6
    # Field 접근
    # --------------------------------------------------------

    step6_access_fields(
        data
    )


    # --------------------------------------------------------
    # STEP 7
    # Array → List
    # --------------------------------------------------------

    step7_array_to_list(
        data
    )


    # --------------------------------------------------------
    # STEP 8
    # null → None
    # --------------------------------------------------------

    step8_null_to_none()


    # --------------------------------------------------------
    # STEP 9
    # None 조건 처리
    # --------------------------------------------------------

    step9_handle_none()


    # --------------------------------------------------------
    # STEP 10
    # 실제 Ollama 호출
    # --------------------------------------------------------

    content = step10_ollama()


    # --------------------------------------------------------
    # STEP 11
    # Ollama 응답 Type
    # --------------------------------------------------------

    step11_ollama_type(
        content
    )


    # --------------------------------------------------------
    # STEP 12
    # Ollama 응답 Parsing
    # --------------------------------------------------------

    ollama_data = step12_parse_ollama(
        content
    )


    # Parsing 성공 시에만 다음 단계 실행
    if ollama_data is not None:

        # ----------------------------------------------------
        # STEP 13
        # Field / Array 사용
        # ----------------------------------------------------

        step13_use_data(
            ollama_data
        )


        # ----------------------------------------------------
        # STEP 14
        # Business Logic
        # ----------------------------------------------------

        step14_business_logic(
            ollama_data
        )


    # --------------------------------------------------------
    # STEP 15
    # Parsing Error
    # --------------------------------------------------------

    step15_parsing_error()


    # --------------------------------------------------------
    # STEP 16
    # try-except
    # --------------------------------------------------------

    step16_safe_parsing()


    # --------------------------------------------------------
    # STEP 17
    # Mini Challenge
    # --------------------------------------------------------

    step17_challenge()