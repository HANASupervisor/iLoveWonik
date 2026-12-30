"""기존 방식의 Agent별 Tool 연결 설정 중복을 관찰하는 예시."""
from src.tool_definitions import CALCULATOR_TOOL
from src.tools import calculator

# 별도 Agent 구현 시 Tool 목록과 실행 매핑을 반복 구성하는 사례
agent_a_tools = [CALCULATOR_TOOL]
agent_a_registry = {"calculator": calculator}
agent_b_tools = [CALCULATOR_TOOL]
agent_b_registry = {"calculator": calculator}

print("Agent A 등록 Tool:", list(agent_a_registry))
print("Agent B 등록 Tool:", list(agent_b_registry))
print("동일 함수 재사용 가능:", agent_a_registry["calculator"] is agent_b_registry["calculator"])
print("하지만 Agent별 Tool 등록 및 호출 처리 설정은 필요할 수 있습니다.")
