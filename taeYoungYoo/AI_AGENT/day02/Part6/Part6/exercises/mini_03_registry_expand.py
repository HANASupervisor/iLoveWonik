"""Mini 3: Print the expanded registry and query a product."""
from AI_AGENT.day02.Part6.Part6.agent.registry import build_registry,tool_definitions
from AI_AGENT.day02.Part6.Part6.exercises.common import show
import json
if __name__=='__main__':
    print('=== 확장된 Tool Registry ===')
    print(json.dumps(tool_definitions(build_registry()),ensure_ascii=False,indent=2))
    show('P002 제품의 가격을 알려주세요.')
