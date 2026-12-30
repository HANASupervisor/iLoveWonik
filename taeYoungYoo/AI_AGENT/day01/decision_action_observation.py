#########################################################################################################################################
"""Mini 2: Decision / Action / Observation 모의 실습."""
import json

# 질문을 읽고 사용할 도구 결정
def select_tool(question):
    if "날씨" in question:
        city = next((c for c in ("서울", "부산") if c in question), None)
        if city is None:
            return None
        return {"name": "get_weather", "arguments": {"city": city}}
    if "계산" in question:
        return {"name": "calculator", "arguments": {"a": 10, "b": 5, "operation": "+"}}
    return None


# 날짜 함수 정의
def get_weather(city):
    data = {"서울": {"weather": "맑음", "temp": 18}, "부산": {"weather": "흐림", "temp": 21}, "서울": {"weather": "눈", "temp": 18}}
    return {"city": city, **data[city]} if city in data else {"city": city, "error": "날씨 정보가 없습니다."}


# 계산기 함수 정의
def calculator(a, b, operation):
    if operation == "+": return a + b
    if operation == "-": return a - b
    if operation == "*": return a * b
    if operation == "/":
        if b == 0: raise ValueError("0으로 나눌 수 없습니다.")
        return a / b
    raise ValueError("지원하지 않는 연산입니다.")


# 등록된 tool 정의
def execute_tool(decision):
    registry = {"get_weather": get_weather, "calculator": calculator}
    name = decision["name"]
    if name not in registry: raise ValueError("등록되지 않은 Tool입니다.")
    return registry[name](**decision["arguments"])



def create_answer(name, result):
    if isinstance(result, dict) and "error" in result:
        return "Tool 실행 오류: " + result["error"]
    if name == "get_weather":
        return f"{result['city']}의 날씨는 {result['weather']}이고, 기온은 {result['temp']}°C입니다."
    return f"계산 결과는 {result}입니다."


def run_agent(question):
    print("[User Question]", question)
    decision = select_tool(question)
    print("[Decision]", json.dumps(decision, ensure_ascii=False))
    if decision is None:
        print("사용할 Tool이 결정되지 않았습니다.")
        return None
    print("[Action]", decision["name"], decision["arguments"])
    try:
        result = execute_tool(decision)
    except (ValueError, TypeError, KeyError) as exc:
        result = {"error": str(exc)}
    print("[Observation]", json.dumps(result, ensure_ascii=False))
    answer = create_answer(decision["name"], result)
    print("[Final Answer]", answer)
    return answer


if __name__ == "__main__":
    run_agent("서울의 날씨를 알려주세요.")



#########################################################################################################################################
# 모를 만한 함수 정의(json.dumps())
# import json

# data = {
#     "name": "홍길동",
#     "age": 26,
#     "city": "서울"
# }

# # json.dumps(): Python의 dict, list 같은 데이터를 JSON 문자열로 바꾸는 역할
# print(type(data)) # dict
# print(json.dumps(data, ensure_ascii=False)) 
# print(type(json.dumps(data, ensure_ascii=False))) # <class str>


#########################################################################################################################################
# # 모를만한 함수 정의(isinstance())
# a = 10
# b = "안녕하세요"
# c = [1, 2, 3]
# d = {"name": "홍길동"}

# print(isinstance(a, int)) # True
# print(isinstance(b, str)) # True
# print(isinstance(c, list)) # True
# print(isinstance(d, dict)) # True

# print(isinstance(a, dict)) # False