import requests


# ============================================
# Ollama Local API 설정
# ============================================

OLLAMA_URL = "http://localhost:11434/api/generate"

# ollama list에서 확인한 실제 모델명으로 변경하세요.
MODEL_NAME = "llama3.2"


# ============================================
# Ollama API 호출 함수
# ============================================

def ask_ollama(prompt):
    """
    사용자 Prompt를 Ollama Local LLM에 전달하고
    생성된 Response를 반환한다.
    """

    # ----------------------------------------
    # 1. Request Body 구성
    # ----------------------------------------

    data = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        # ------------------------------------
        # 2. HTTP POST Request
        # ------------------------------------

        response = requests.post(
            OLLAMA_URL,
            json=data,
            timeout=120
        )

        # ------------------------------------
        # 3. HTTP 오류 확인
        # ------------------------------------

        response.raise_for_status()

        # ------------------------------------
        # 4. JSON Response 변환
        # ------------------------------------

        result = response.json()

        # ------------------------------------
        # 5. LLM이 생성한 Response 반환
        # ------------------------------------

        return result["response"]

    except requests.exceptions.ConnectionError:
        return (
            "[연결 오류]\n"
            "Ollama가 실행 중인지 확인하세요.\n"
            "Endpoint: http://localhost:11434"
        )

    except requests.exceptions.Timeout:
        return (
            "[시간 초과]\n"
            "모델 응답 시간이 너무 오래 걸립니다."
        )

    except requests.exceptions.HTTPError as e:
        return f"[HTTP 오류]\n{e}"

    except KeyError:
        return (
            "[Response 오류]\n"
            "응답 JSON에서 'response' 필드를 찾을 수 없습니다."
        )

    except Exception as e:
        return f"[기타 오류]\n{e}"


# ============================================
# Main Program
# ============================================

def main():

    print("=" * 60)
    print("Ollama Local LLM API 실습")
    print("=" * 60)

    print()
    print("[API 설정]")
    print(f"Endpoint : {OLLAMA_URL}")
    print("Method   : POST")
    print(f"Model    : {MODEL_NAME}")
    print()

    # ----------------------------------------
    # 사용자 Prompt 입력
    # ----------------------------------------

    prompt = input("질문을 입력하세요: ").strip()

    if not prompt:
        print("질문이 입력되지 않았습니다.")
        return

    print()
    print("LLM에게 질문을 전달합니다...")
    print()

    # ----------------------------------------
    # Ollama API 호출
    # ----------------------------------------

    answer = ask_ollama(prompt)

    # ----------------------------------------
    # Response 출력
    # ----------------------------------------

    print("=" * 60)
    print("LLM Response")
    print("=" * 60)

    print(answer)


# ============================================
# Program Start
# ============================================

if __name__ == "__main__":
    main()