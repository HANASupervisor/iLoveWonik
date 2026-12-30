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
삼성전자는 2026년 9월 15일 서울에서
새로운 인공지능 기능을 탑재한 Galaxy AI 제품을 발표했다.

이번 신제품은 인공지능 기능을 강화하여
사용자의 일상생활과 업무를 더욱 편리하게 지원하는 것을
목표로 하고 있다.

삼성전자는 새로운 AI 기능을 통해
글로벌 AI 시장에서 경쟁력을 강화할 계획이라고 밝혔다.

제품 가격은 약 150만원이며,
정식 판매는 다음 달부터 시작될 예정이다.
"""

prompt = f"""
다음 문서를 핵심 내용 중심으로
3문장으로 요약해 주세요.

원문에 있는 사실만 사용하고
추측이나 의견은 포함하지 마세요.

문서:
{document}
"""

answer = ask_ollama(prompt)

print(answer)