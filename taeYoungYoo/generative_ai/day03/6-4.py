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
# 모든 정보가 존재하는 경우
# ============================================================

def step1_all_fields():

    print("\n" + "=" * 60)
    print("STEP 1. 모든 정보가 존재하는 경우")
    print("=" * 60)

    text = """
    김민수는 ABC Tech에서 AI Engineer로 근무합니다.
    """

    prompt = f"""
    다음 문장에서 정보를 추출하세요.

    [문장]
    {text}

    반드시 다음 JSON 구조로 출력하세요.

    {{
    "name": null,
    "company": null,
    "job": null
    }}

    규칙:
    1. 문장에 명시된 정보만 사용하세요.
    2. 정보가 없으면 null을 사용하세요.
    3. 없는 정보를 추측하지 마세요.
    4. 모든 Field를 반드시 출력하세요.
    5. 추가 설명을 하지 마세요.
    6. Markdown Code Fence를 사용하지 마세요.
    7. JSON 객체만 출력하세요.
    """

    content = call_ollama(prompt)

    print("\n[입력 문장]")
    print(text)

    print("\n[LLM 응답]")
    print(content)

    data = parse_json(content)

    if data is not None:

        print("\n[추출 결과]")
        print("이름 :", data["name"])
        print("회사 :", data["company"])
        print("직무 :", data["job"])


# ============================================================
# STEP 2
# job 정보가 없는 경우
# ============================================================

def step2_missing_job():

    print("\n" + "=" * 60)
    print("STEP 2. job 정보가 없는 경우")
    print("=" * 60)

    text = """
박서연은 XYZ Labs에서 근무합니다.
"""

    prompt = f"""
다음 문장에서 정보를 추출하세요.

[문장]
{text}

반드시 다음 JSON 구조로 출력하세요.

{{
  "name": null,
  "company": null,
  "job": null
}}

규칙:
1. 문장에 명시된 정보만 사용하세요.
2. 정보가 없으면 null을 사용하세요.
3. 없는 정보를 추측하지 마세요.
4. 모든 Field를 반드시 출력하세요.
5. 추가 설명을 하지 마세요.
6. Markdown Code Fence를 사용하지 마세요.
7. JSON 객체만 출력하세요.
"""

    content = call_ollama(prompt)

    print("\n[입력 문장]")
    print(text)

    print("\n[LLM 응답]")
    print(content)

    data = parse_json(content)

    if data is not None:

        print("\n[추출 결과]")
        print("이름 :", data["name"])
        print("회사 :", data["company"])
        print("직무 :", data["job"])


# ============================================================
# STEP 3
# 추측 금지 규칙 없이 실행
# ============================================================

def step3_without_missing_rule():

    print("\n" + "=" * 60)
    print("STEP 3. 추측 금지 규칙 없이 실행")
    print("=" * 60)

    text = """
박서연은 XYZ Labs에서 근무합니다.
"""

    prompt = f"""
다음 문장에서 이름, 회사, 직무를 추출하세요.

[문장]
{text}

다음 JSON 구조로 출력하세요.

{{
  "name": null,
  "company": null,
  "job": null
}}

JSON 객체만 출력하세요.
"""

    content = call_ollama(prompt)

    print("\n[입력 문장]")
    print(text)

    print("\n[LLM 응답]")
    print(content)

    print(
        "\nCheck: 원문에 없는 직무를 "
        "LLM이 임의로 생성했는지 확인하세요."
    )


# ============================================================
# STEP 4
# Missing Value 규칙 적용
# ============================================================

def step4_with_missing_rule():

    print("\n" + "=" * 60)
    print("STEP 4. Missing Value 규칙 적용")
    print("=" * 60)

    text = """
박서연은 XYZ Labs에서 근무합니다.
"""

    prompt = f"""
다음 문장에서 정보를 추출하세요.

[문장]
{text}

반드시 다음 JSON 구조로 출력하세요.

{{
  "name": null,
  "company": null,
  "job": null
}}

규칙:
1. 문장에 명시적으로 존재하는 정보만 사용하세요.
2. 정보가 없으면 반드시 null을 사용하세요.
3. 없는 정보를 추측하거나 만들어내지 마세요.
4. 모든 Field를 반드시 출력하세요.
5. Field를 삭제하지 마세요.
6. 추가 설명을 하지 마세요.
7. Markdown Code Fence를 사용하지 마세요.
8. JSON 객체만 출력하세요.
"""

    content = call_ollama(prompt)

    print("\n[LLM 응답]")
    print(content)

    data = parse_json(content)

    if data is not None:

        print("\n[Missing Field 확인]")
        print("name    :", data["name"])
        print("company :", data["company"])
        print("job     :", data["job"])


# ============================================================
# STEP 5
# 여러 문장을 동일한 Schema로 분석
# ============================================================

def step5_test_sentence(text):

    print("\n" + "=" * 60)
    print("STEP 5. 동일한 Schema로 문장 분석")
    print("=" * 60)

    prompt = f"""
다음 문장에서 사람 정보를 추출하세요.

[문장]
{text}

반드시 다음 JSON 구조로 출력하세요.

{{
  "name": null,
  "company": null,
  "job": null
}}

규칙:
- 문장에 명시된 정보만 사용하세요.
- 정보가 없으면 null을 사용하세요.
- 없는 정보를 추측하지 마세요.
- 모든 Field를 반드시 출력하세요.
- 추가 설명을 하지 마세요.
- Markdown Code Fence를 사용하지 마세요.
- JSON 객체만 출력하세요.
"""

    content = call_ollama(prompt)

    print("\n[입력]")
    print(text)

    print("\n[LLM 응답]")
    print(content)

    data = parse_json(content)

    if data is None:
        return

    print("\n[Field]")
    print("name    :", data["name"])
    print("company :", data["company"])
    print("job     :", data["job"])


# ============================================================
# STEP 6
# Field 삭제 vs null 비교
# ============================================================

def step6_missing_key_vs_null():

    print("\n" + "=" * 60)
    print("STEP 6. Field 삭제 vs null")
    print("=" * 60)

    # --------------------------------------------------------
    # Case 1
    # job Field 자체가 없음
    # --------------------------------------------------------

    json_without_job = '''
{
  "name": "박서연",
  "company": "XYZ Labs"
}
'''

    data1 = json.loads(json_without_job)

    print("\n[Case 1 - job Field 없음]")
    print(data1)

    try:
        print(data1["job"])

    except KeyError as e:
        print("KeyError 발생:", e)


    # --------------------------------------------------------
    # Case 2
    # job Field는 있지만 값이 null
    # --------------------------------------------------------

    json_with_null = '''
{
  "name": "박서연",
  "company": "XYZ Labs",
  "job": null
}
'''

    data2 = json.loads(json_with_null)

    print("\n[Case 2 - job = null]")
    print(data2)

    print("job 값:", data2["job"])
    print("job Type:", type(data2["job"]))


# ============================================================
# STEP 7
# JSON null → Python None
# ============================================================

def step7_null_to_none():

    print("\n" + "=" * 60)
    print("STEP 7. JSON null → Python None")
    print("=" * 60)

    json_string = '''
{
  "name": "박서연",
  "company": "XYZ Labs",
  "job": null
}
'''

    print("\n[JSON]")
    print(json_string)

    data = json.loads(json_string)

    print("\n[Python Dictionary]")
    print(data)

    print("\n[Field]")
    print("name    :", data["name"])
    print("company :", data["company"])
    print("job     :", data["job"])

    print("\n[Type]")
    print("name    :", type(data["name"]))
    print("company :", type(data["company"]))
    print("job     :", type(data["job"]))


# ============================================================
# STEP 8
# None 조건 처리
# ============================================================

def step8_handle_none():

    print("\n" + "=" * 60)
    print("STEP 8. Python에서 None 처리")
    print("=" * 60)

    json_string = '''
{
  "name": "박서연",
  "company": "XYZ Labs",
  "job": null
}
'''

    data = json.loads(json_string)

    print("\n[사용자 정보]")

    print("이름:", data["name"])

    if data["company"] is None:
        print("회사 정보가 없습니다.")
    else:
        print("회사:", data["company"])

    if data["job"] is None:
        print("직무 정보가 없습니다.")
    else:
        print("직무:", data["job"])


# ============================================================
# STEP 9
# null과 [] 비교
# ============================================================

def step9_null_vs_empty_array():

    print("\n" + "=" * 60)
    print("STEP 9. null과 [] 비교")
    print("=" * 60)

    text = """
박서연은 XYZ Labs에서 근무합니다.
"""

    prompt = f"""
다음 문장에서 정보를 추출하세요.

[문장]
{text}

반드시 다음 JSON 구조로 출력하세요.

{{
  "name": null,
  "company": null,
  "job": null,
  "skills": []
}}

규칙:
1. name, company, job은 하나의 값을 갖습니다.
2. 단일 정보가 없으면 null을 사용하세요.
3. skills는 여러 기술을 담는 JSON Array입니다.
4. 기술 정보가 없으면 빈 Array []를 사용하세요.
5. 문장에 없는 정보를 추측하지 마세요.
6. 모든 Field를 반드시 출력하세요.
7. JSON 객체만 출력하세요.
8. 추가 설명이나 Markdown을 출력하지 마세요.
"""

    content = call_ollama(prompt)

    print("\n[LLM 응답]")
    print(content)

    data = parse_json(content)

    if data is None:
        return

    print("\n[결과]")
    print("name   :", data["name"])
    print("company:", data["company"])
    print("job    :", data["job"])
    print("skills :", data["skills"])

    print("\n[Python Type]")
    print("job    :", type(data["job"]))
    print("skills :", type(data["skills"]))


# ============================================================
# STEP 10
# Mini Challenge
# 채용공고에서 누락 정보 찾기
# ============================================================

def step10_challenge():

    print("\n" + "=" * 60)
    print("STEP 10. Mini Challenge")
    print("=" * 60)

    text = """
ABC Tech는 서울에서
Python과 PyTorch 경험자를 모집합니다.
"""

    prompt = f"""
다음 채용공고에서 정보를 추출하세요.

[채용공고]
{text}

반드시 다음 JSON 구조로 출력하세요.

{{
  "company": null,
  "position": null,
  "location": null,
  "skills": []
}}

규칙:
1. company는 회사명입니다.
2. position은 모집 직무입니다.
3. location은 근무 지역입니다.
4. skills는 필요한 기술 목록입니다.
5. 원문에 명시된 정보만 사용하세요.
6. 단일 정보가 없으면 null을 사용하세요.
7. skills 정보가 없으면 []를 사용하세요.
8. 원문에 없는 직무를 추측하지 마세요.
9. 모든 Field를 반드시 출력하세요.
10. JSON 객체만 출력하세요.
11. 추가 설명이나 Markdown을 출력하지 마세요.
"""

    content = call_ollama(prompt)

    print("\n[채용공고]")
    print(text)

    print("\n[LLM 응답]")
    print(content)

    data = parse_json(content)

    if data is None:
        return

    print("\n[추출 결과]")
    print("회사     :", data["company"])
    print("직무     :", data["position"])
    print("근무 지역:", data["location"])
    print("기술     :", data["skills"])

    print("\n[Missing Value 확인]")

    if data["position"] is None:
        print(
            "✓ position 정보가 없으므로 "
            "null로 처리되었습니다."
        )
    else:
        print(
            "주의: 원문에 없는 position이 "
            "생성되었는지 확인하세요."
        )


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    # STEP 1
    # 모든 정보 존재
    step1_all_fields()

    # STEP 2
    # job 누락
    step2_missing_job()

    # STEP 3
    # 추측 금지 규칙 없이 실행
    step3_without_missing_rule()

    # STEP 4
    # Missing Value 규칙 추가
    step4_with_missing_rule()

    # STEP 5-1
    # 모든 정보 존재
    step5_test_sentence(
        "김민수는 ABC Tech에서 "
        "AI Engineer로 근무합니다."
    )

    # STEP 5-2
    # job 없음
    step5_test_sentence(
        "박서연은 XYZ Labs에서 근무합니다."
    )

    # STEP 5-3
    # company 없음
    step5_test_sentence(
        "이준호는 Data Scientist입니다."
    )

    # STEP 6
    # Field 삭제 vs null
    step6_missing_key_vs_null()

    # STEP 7
    # null → None
    step7_null_to_none()

    # STEP 8
    # None 조건 처리
    step8_handle_none()

    # STEP 9
    # null vs []
    step9_null_vs_empty_array()

    # STEP 10
    # Mini Challenge
    step10_challenge()