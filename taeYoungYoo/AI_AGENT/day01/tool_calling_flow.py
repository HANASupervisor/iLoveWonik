"""Mini 3: User Question → Decision → Action → Observation → Final Answer."""
import argparse
import json

FLOW_CARDS = {"A": "Action", "B": "User Question", "C": "Final Answer", "D": "Decision", "E": "Observation"}
CORRECT_ORDER = ["B", "D", "A", "E", "C"]


# 날씨 함수
def get_weather(city, date):
    """실습용 가상 날씨 정보이며 실제 예보가 아닙니다."""
    data = {"서울": {"weather": "맑음", "temp": 18}, "부산": {"weather": "흐림", "temp": 21}}
    if city not in data:
        return {"city": city, "date": date, "error": "날씨 정보가 없습니다."}
    # 
    return {"city": city, "date": date, **data[city]}


# 날씨와 날짜를 반환하는 함수
def decision_step(question):
    if "날씨" not in question:
        return None
    city = next((name for name in ("서울", "부산") if name in question), None)
    if city is None:
        return None
    # 내일이라는 단어가 있다면 "내일"을 넣고 "오늘"이라면 오늘을 넣어라
    date = "내일" if "내일" in question else "오늘"
    return {"name": "get_weather", "arguments": {"city": city, "date": date}}


# 등록된 툴을 실행한 결과값 반환하는 함수
def action_step(decision):
    if decision["name"] != "get_weather":
        raise ValueError("등록되지 않은 Tool입니다.")
    return get_weather(**decision["arguments"])


# 
def observation_step(result):
    return result if isinstance(result, dict) else {"result": result}


def final_answer_step(observation):
    if "error" in observation:
        return observation["error"]
    return (f"{observation['date']} {observation['city']}의 날씨는 "
            f"{observation['weather']}이고, 기온은 {observation['temp']}°C입니다.")


def run_agent(question):
    print("=" * 50, "Tool Calling End-to-End (가상 데이터)", "=" * 50, sep="\n")
    print("\n[1] User Question\n" + question)
    decision = decision_step(question)
    print("\n[2] Decision")
    if decision is None:
        print("사용할 Tool이 결정되지 않았습니다.")
        return None
    print(json.dumps(decision, ensure_ascii=False, indent=2))
    print("\n[3] Action\n실행 Tool:", decision["name"])
    try:
        result = action_step(decision)
    except (ValueError, TypeError, KeyError) as exc:
        result = {"error": str(exc)}
    observation = observation_step(result)
    print("\n[4] Observation\n" + json.dumps(observation, ensure_ascii=False, indent=2))
    answer = final_answer_step(observation)
    print("\n[5] Final Answer\n" + answer)
    return answer


def flow_quiz():
    print("단계 카드:", ", ".join(f"{k}={v}" for k, v in FLOW_CARDS.items()))
    answer = input("실행 순서 입력 (예: B D A E C): ").upper().replace(",", " ").split()
    if answer == CORRECT_ORDER:
        print("정답입니다! B → D → A → E → C")
    else:
        print("다시 확인해 보세요. 정답: B → D → A → E → C")


if __name__ == "__main__":
    # argparse.ArgumentParser()는 명령줄 인자를 처리하기 위한 객체를 만드는 생성자
    parser = argparse.ArgumentParser(description="Tool Calling 흐름 맞히기")
    parser.add_argument("--question", default="내일 서울의 날씨가 어때?") # 프로그램에서 사용할 명령줄 인자를 등록하는 메서드
    parser.add_argument("--quiz", action="store_true", help="단계 순서 맞히기 퀴즈")
    
    # 실제로 터미널에서 전달된 인자들을 읽고, 앞서 등록한 규칙에 따라 분석해서 반환하는 메서드 
    args = parser.parse_args()
    # --quiz를 실행했으면 flow_quiz함수 실행하고 실행안했으면 run_agent실행한다.
    if args.quiz:
        flow_quiz()
    else:
        run_agent(args.question)


# python tool_calling_flow.py --question "내일 부산 날씨 알려줘"
# python tool_calling_flow.py --quiz