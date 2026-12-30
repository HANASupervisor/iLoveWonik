import requests

def ask_ollama(prompt, model='llama3.2'):
    url = 'http://localhost:11434/api/generate'

    data ={
        'model': model,
        'prompt': prompt,
        'stream': False
    }

    response = requests.post(url, json=data)
    result = response.json()

    return result['response']

document = '''
삼성전자는 2026년 9월 15일 서울에서
새로운 인공지능 기능을 탑재한 Galaxy AI 제품을 발표했다.

제품 가격은 약 150만원이며,
정식 판매는 다음 달부터 시작될 예정이다.
'''

prompt = f"""
다음 문서에서 아래 정보를 추출해 주세요.

- 기업명
- 제품명
- 발표일
- 발표 장소
- 가격

문서에 없는 정보는 "정보 없음"으로 표시하세요.

결과는 JSON 형식으로 출력하세요.
JSON 이외의 설명은 출력하지 마세요.

문서:
{document}
"""

answer = ask_ollama(prompt)

print(answer)