import requests

document = """
ABC Tech는 2026년 서울에서
생성형 AI 기반 문서 분석 서비스를 출시했다.

이 서비스는 LLM을 활용하여
기업 문서를 자동으로 요약하고
주요 정보를 추출한다.

서비스 이용 가격은 월 10만원부터 시작한다.
"""

prompt1 = f"""
다음 문서를 요약해 주세요.

문서:
{document}
"""

prompt2 = f"""
다음 문서를 3문장으로 요약해 주세요.

문서:
{document}
"""

prompt3 = f"""
다음 문서의 핵심 내용을
3개의 Bullet Point로 정리해 주세요.

문서:
{document}
"""

prompt4 = f"""
다음 문서를 요약해 주세요.

조건:
- 핵심 내용을 3개의 Bullet Point로 작성
- 각 항목은 한 문장
- 쉬운 표현 사용
- 가격 정보 포함
- 원문에 없는 내용 추가 금지

문서:
{document}
"""

def ask_ollama(prompt, model='llama3.2'):
    url = f"http://localhost:11434/api/generate"

    data = {
        'model': model,
        'prompt': prompt,
        'stream': False
    }

    response = requests.post(url, json=data)
    result = response.json()
    return result['response']

result1 = ask_ollama(prompt1)
result2 = ask_ollama(prompt2)
result3 = ask_ollama(prompt3)
result4 = ask_ollama(prompt4)

print("=== Constraint 없음 ===")
print(result1)

print("\n=== 길이 Constraint ===")
print(result2)

print("\n=== 형식 Constraint ===")
print(result3)

print("\n=== 여러 Constraint ===")
print(result4)
