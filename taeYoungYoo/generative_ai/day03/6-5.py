text = """
ABC Tech는 AI Engineer를 모집합니다.
근무지는 서울이며,
Python과 PyTorch 경험이 필요합니다.
"""

user_prompt = f"""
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
1. company는 회사명입니다.
2. position은 모집 직무입니다.
3. location은 근무 지역입니다.
4. skills는 필요한 기술 목록이며 JSON Array로 출력하세요.
5. 문장에 없는 정보는 추측하지 마세요.
6. 단일 정보가 없으면 null을 사용하세요.
7. 기술 정보가 없으면 빈 Array []를 사용하세요.
8. 모든 Field를 반드시 출력하세요.
9. 설명 문장을 추가하지 마세요.
10. Markdown Code Block을 사용하지 마세요.
11. JSON 객체만 출력하세요.
"""

import requests

url = "http://localhost:11434/api/chat"

text = """
ABC Tech는 AI Engineer를 모집합니다.
근무지는 서울이며,
Python과 PyTorch 경험이 필요합니다.
"""

user_prompt = f"""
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
- company는 회사명입니다.
- position은 모집 직무입니다.
- location은 근무 지역입니다.
- skills는 필요한 기술 목록이며 JSON Array로 출력하세요.
- 문장에 없는 정보는 추측하지 마세요.
- 단일 정보가 없으면 null을 사용하세요.
- 기술 정보가 없으면 []를 사용하세요.
- 모든 Field를 출력하세요.
- 설명이나 Markdown을 추가하지 마세요.
- JSON 객체만 출력하세요.
"""

payload = {
    "model": "llama3.2",
    "messages": [
        {
            "role": "user",
            "content": user_prompt
        }
    ],
    "stream": False
}

response = requests.post(url, json=payload)
result = response.json()

content = result["message"]["content"]

print(content)

import json

data = json.loads(content)

print(data)
print(type(data))

print("회사:", data["company"])
print("직무:", data["position"])
print("근무지:", data["location"])
print("기술:", data["skills"])