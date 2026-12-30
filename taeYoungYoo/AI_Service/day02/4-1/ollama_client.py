import requests
from config import OLLAMA_BASE_URL, OLLAMA_MODEL, REQUEST_TIMEOUT

class OllamaError(Exception):
    pass

def ask_ollama(message: str, model: str = OLLAMA_MODEL) -> str:
    url = f'{OLLAMA_BASE_URL}/api/generate'
    payload = {'model': model, 'prompt': message, 'stream': False}
    try:
        response = requests.post(url, json=payload, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        data = response.json()
        answer = data.get('response')
        if not isinstance(answer, str):
            raise OllamaError('Ollama 응답에 유효한 response 필드가 없습니다.')
        return answer
    except requests.exceptions.ConnectionError as exc:
        raise OllamaError('Ollama 서버에 연결할 수 없습니다.') from exc
    except requests.exceptions.Timeout as exc:
        raise OllamaError('Ollama 응답 시간이 초과되었습니다.') from exc
    except requests.exceptions.HTTPError as exc:
        raise OllamaError(f'Ollama HTTP 오류: {exc.response.status_code}') from exc
    except requests.exceptions.RequestException as exc:
        raise OllamaError(f'Ollama 요청 오류: {exc}') from exc
    except ValueError as exc:
        raise OllamaError('Ollama JSON 응답 처리 실패') from exc
