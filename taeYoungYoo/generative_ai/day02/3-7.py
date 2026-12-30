import requests

text = """
ABC Tech는 생성형 AI 기반 문서 분석 서비스를 출시했다.

이 서비스는 LLM을 활용하여 기업 문서를 자동으로 요약하고
주요 정보를 추출할 수 있다.

회사는 이번 서비스를 통해 기업의 문서 처리 시간을 줄이고
업무 효율성을 높이는 것을 목표로 하고 있다.
"""

def ask_ollama(prompt, model="llama3.2"):
    url = "http://localhost:11434/api/generate"

    data = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(url, json=data)
    result = response.json()

    return result["response"]

prompt = f"""
다음 문서를 3문장으로 요약해 주세요.

문서:
{text}
"""

text = """
SmartNote AI는 회의 내용을 자동으로 정리하는 AI 서비스이다.

사용자가 회의 음성을 입력하면
AI가 핵심 내용을 분석하여 회의록을 생성한다.

또한 주요 결정 사항과 해야 할 업무를 자동으로 정리해 준다.
"""

prompt = f"""
다음 문서를 3문장으로 요약해 주세요.

문서:
{text}
"""

result = ask_ollama(prompt)

print(result)

text = """
지난 주말 부산으로 여행을 다녀왔다.

해운대에서 바다를 보고 근처 시장에서 다양한 음식을 먹었다.
특히 저녁에 본 광안대교의 야경이 매우 인상적이었다.

짧은 여행이었지만 편안하게 쉬면서 좋은 시간을 보냈다.
"""

prompt = f"""
다음 문서를 3문장으로 요약해 주세요.

문서:
{text}
"""

result = ask_ollama(prompt)

print(result)


text = """
안녕하세요.

이번 주 금요일 오후 2시에 예정된 프로젝트 회의와 관련하여
회의 장소가 3층 회의실에서 5층 대회의실로 변경되었습니다.

참석자분들은 변경된 장소를 확인해 주시고
회의 시작 10분 전까지 입장해 주시기 바랍니다.

감사합니다.
"""
prompt = f"""
다음 문서를 3문장으로 요약해 주세요.

문서:
{text}
"""

result = ask_ollama(prompt)

print(result)

text = """
서버 점검 안내입니다.

10월 10일 오전 2시부터 오전 4시까지
시스템 정기 점검이 진행됩니다.

점검 시간 동안 일부 서비스 이용이 제한될 수 있습니다.
"""

prompt = f"""
다음 문서를 3문장으로 요약해 주세요.

문서:
{text}
"""

result = ask_ollama(prompt)

print(result)