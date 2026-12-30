import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2"


def call_ollama(prompt: str) -> str:
    """Ollama API 호출. 연결 실패 시 오류를 출력하고 예외를 다시 발생시킵니다."""
    payload = {"model": MODEL_NAME, "prompt": prompt, "stream": False}
    response = requests.post(OLLAMA_URL, json=payload, timeout=120)
    response.raise_for_status()
    return response.json().get("response", "")


if __name__ == "__main__":
    try:
        print(call_ollama("MCP가 무엇인지 한 문장으로 설명해 주세요."))
    except requests.RequestException as error:
        print(f"Ollama 호출 오류: {error}")
