"""Agent flow: question -> tool selection -> dispatch -> tool results -> final answer."""
import json
import os
from .registry import build_registry,dispatch,tool_definitions
from .llm import ollama_chat,mock_route,format_mock_answer

SYSTEM='당신은 한국어로 답하는 실습용 AI Agent입니다. 도구가 필요한 경우 제공된 Tool을 사용하세요. 제품 가격과 재고는 반드시 조회 결과만 사용하고, 없는 제품 정보를 지어내지 마세요. 도구가 필요 없는 질문에는 직접 답하세요.'

def run_agent(question,mode=None,rename_product=False):
    registry=build_registry(rename_product)
    mode=mode or os.getenv('AGENT_MODE','ollama')
    if mode not in ('ollama','mock'): raise ValueError('mode must be ollama or mock')
    messages=[{'role':'system','content':SYSTEM},{'role':'user','content':question}]
    if mode=='mock':
        calls=mock_route(question,registry)
    else:
        first=ollama_chat(messages,tool_definitions(registry))
        messages.append(first)
        calls=[]
        for call in first.get('tool_calls',[]):
            fn=call.get('function',{})
            args=fn.get('arguments',{})
            if isinstance(args,str):
                try: args=json.loads(args)
                except json.JSONDecodeError: args={'_invalid_json':args}
            calls.append({'name':fn.get('name',''),'arguments':args})
    results=[]
    for call in calls:
        result=dispatch(registry,call['name'],call['arguments'])
        results.append({'tool':call['name'],'arguments':call['arguments'],'result':result})
        if mode=='ollama':
            messages.append({'role':'tool','name':call['name'],'content':json.dumps(result,ensure_ascii=False)})
    if mode=='mock': answer=format_mock_answer(results,question)
    elif results:
        answer=ollama_chat(messages).get('content','')
    else:
        answer=first.get('content','')
    return {'question':question,'mode':mode,'selected_tools':calls,'executions':results,'answer':answer}
