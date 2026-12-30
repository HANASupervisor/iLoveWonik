"""Mini 4: Expose get_product Python function as get_item to the LLM."""
from AI_AGENT.day02.Part6.Part6.agent.registry import build_registry
from AI_AGENT.day02.Part6.Part6.exercises.common import show

if __name__=='__main__':
    print('등록된 Tool:',list(build_registry(rename_product=True)))
    show('P002 제품의 정보를 알려주세요.',rename_product=True)
