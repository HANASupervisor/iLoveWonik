import requests

OLLAMA_URL = 'http://localhost:11434/api/generate'
MODEL_NAME = "gemma3:1b"

def call_ollama(prompt: str, json_mode: bool = False) -> str:
    payload = {'model': MODEL_NAME, 'prompt': prompt, 'stream': False, 'options': {'temperature': 0}}
    if json_mode:
        payload['format'] = 'json'
    response = requests.post(OLLAMA_URL, json=payload, timeout=120)
    response.raise_for_status()
    return response.json()['response']

if __name__ == '__main__':
    print(call_ollama('MCP를 한 문장으로 설명해 주세요.'))
