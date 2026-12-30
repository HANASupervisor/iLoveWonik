"""Agent flow: question -> tool selection -> dispatch -> tool results -> final answer."""
import json
import os
from .registry import build_registry,dispatch,tool_definitions
from .llm import ollama_chat,mock_route,format_mock_answer

# LLM에게 역할과 규칙을 알려주는 문자열
SYSTEM='당신은 한국어로 답하는 실습용 AI Agent입니다. 도구가 필요한 경우 제공된 Tool을 사용하세요. 제품 가격과 재고는 반드시 조회 결과만 사용하고, 없는 제품 정보를 지어내지 마세요. 도구가 필요 없는 질문에는 직접 답하세요.'

def run_agent(question,mode=None,rename_product=False):
    # STEP 1. 사용할 수 있는 Tool 목록을 Registry에 등록
    registry=build_registry(rename_product)
    # STEP 2. Agent 실행 모드 결정
    mode=mode or os.getenv('AGENT_MODE','ollama')
    # STEP 3. 실행 모드가 올바른지 검사
    if mode not in ('ollama','mock'): 
        raise ValueError('mode must be ollama or mock')
    # STEP 4. LLM에 전달할 대화 메시지 생성
    messages=[{'role':'system','content':SYSTEM},{'role':'user','content':question}]
    # STEP 5. 실행 모드에 따라 Tool 선택 방식 결정
    if mode=='mock':
        calls=mock_route(question,registry)
    else:
        # STEP 5-2. Ollama 모드: LLM에게 Tool 선택 요청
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
    
    # 
    if mode=='mock': 
        answer=format_mock_answer(results,question)
    elif results:
        answer=ollama_chat(messages).get('content','')
    else:
        answer=first.get('content','')
    return {'question':question,'mode':mode,'selected_tools':calls,'executions':results,'answer':answer}
