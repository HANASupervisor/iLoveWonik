import requests

def ask_ollama(prompt, model='llama3.2'):
    url = 'http://localhost:11434/api/generate'

    data = {
        'model': model,
        'prompt': prompt,
        'stream': False
    }

    response = requests.post(url, json=data)
    result = response.json()

    return result['response']

text = "배송이 정말 빨라서 만족합니다."

prompt = f"""
다음 문장의 감성을
긍정, 중립, 부정 중 하나로 분류해 주세요.

결과는 Label 하나만 출력해 주세요.

문장:
{text}
"""

answer = ask_ollama(prompt)
print(answer)