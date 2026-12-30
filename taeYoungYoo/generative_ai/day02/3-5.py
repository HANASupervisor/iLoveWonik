import requests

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

document = """
ABC Tech는 생성형 AI 기반 문서 분석 서비스를 출시했다.

이 서비스는 LLM을 활용하여
기업 문서를 자동으로 요약하고
주요 정보를 추출한다.

서비스 가격은 월 10만원부터 시작한다.
"""

prompt = f"""
다음 문서를 요약해 주세요.

조건:
- 핵심 내용을 3개의 Bullet Point로 작성하세요.
- 초보자도 이해할 수 있는 쉬운 표현을 사용하세요.
- 서비스 기능과 가격을 포함하세요.
- 원문에 없는 내용은 추가하지 마세요.

문서:
{document}
"""

answer = ask_ollama(prompt)
print(answer)