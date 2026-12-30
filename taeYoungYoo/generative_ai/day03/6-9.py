import json
import requests


def validate_data(data):

    required_fields = [
        "intent",
        "summary",
        "priority",
        "keywords"
    ]

    for field in required_fields:
        if field not in data:
            print(f"Validation 실패: {field} Field 없음")
            return False

    if not isinstance(data["intent"], str):
        print("Validation 실패: intent Type 오류")
        return False

    if not isinstance(data["summary"], str):
        print("Validation 실패: summary Type 오류")
        return False

    if not isinstance(data["priority"], str):
        print("Validation 실패: priority Type 오류")
        return False

    if not isinstance(data["keywords"], list):
        print("Validation 실패: keywords Type 오류")
        return False

    allowed_priorities = ["low", "medium", "high"]

    if data["priority"] not in allowed_priorities:
        print("Validation 실패: 잘못된 priority")
        return False

    if len(data["keywords"]) == 0:
        print("Validation 실패: keywords가 비어 있음")
        return False

    for keyword in data["keywords"]:
        if not isinstance(keyword, str):
            print("Validation 실패: keyword Type 오류")
            return False

    return True


# 1. 사용자 입력
user_input = input("고객 문의를 입력하세요: ")


# 2. Prompt
prompt = f"""
다음 고객 문의를 분석하세요.

[고객 문의]
{user_input}

반드시 다음 JSON 구조로 출력하세요.

{{
  "intent": null,
  "summary": null,
  "priority": null,
  "keywords": []
}}

규칙:
- intent는 문의 유형입니다.
- summary는 문의 내용을 짧게 요약합니다.
- priority는 low, medium, high 중 하나입니다.
- keywords는 핵심 키워드 목록입니다.
- keywords는 JSON Array로 출력하세요.
- 모든 Field를 반드시 출력하세요.
- 없는 정보를 임의로 만들어내지 마세요.
- 추가 설명을 하지 마세요.
- Markdown Code Fence를 사용하지 마세요.
- JSON 객체만 출력하세요.
"""


# 3. Ollama 호출
url = "http://localhost:11434/api/chat"

payload = {
    "model": "llama3.2",
    "messages": [
        {
            "role": "user",
            "content": prompt
        }
    ],
    "stream": False
}

try:
    response = requests.post(
        url,
        json=payload,
        timeout=60
    )

    response.raise_for_status()

except requests.RequestException as e:
    print("Ollama 호출 실패:", e)
    raise SystemExit


result = response.json()
content = result["message"]["content"]

print("\n=== LLM 원본 응답 ===")
print(content)


# 4. JSON Parsing
try:
    data = json.loads(content)

except json.JSONDecodeError as e:
    print("\nParsing 실패")
    print("오류:", e)
    raise SystemExit


print("\nParsing 성공")


# 5. Validation
if not validate_data(data):
    print("Validation 실패")
    raise SystemExit

print("Validation 성공")


# 6. 결과 사용
print("\n=== 고객 문의 분석 결과 ===")
print("문의 유형:", data["intent"])
print("요약:", data["summary"])
print("우선순위:", data["priority"])

print("키워드:")

for keyword in data["keywords"]:
    print("-", keyword)


# 7. Business Logic
print("\n=== 자동 처리 ===")

if data["priority"] == "high":
    print("긴급 상담 Queue로 전달합니다.")

elif data["priority"] == "medium":
    print("일반 상담 Queue로 전달합니다.")

else:
    print("자동 응답 대상으로 처리합니다.")