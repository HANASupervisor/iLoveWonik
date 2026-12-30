import requests
from config import OLLAMA_URL, OLLAMA_MODEL

def call_llm(prompt: str) -> str:
    response = requests.post(
        OLLAMA_URL,
        json={'model': OLLAMA_MODEL, 'prompt': prompt, 'stream': False},
        timeout=120,
    )
    response.raise_for_status()
    payload = response.json()
    answer = payload.get('response', '').strip()
    if not answer:
        raise RuntimeError('Ollama가 빈 답변을 반환했습니다.')
    return answer
