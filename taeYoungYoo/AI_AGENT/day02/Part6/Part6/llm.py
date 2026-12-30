"""Ollama native tool-calling and deterministic offline demo routing."""
import json
import os
import re
from urllib.request import Request,urlopen
from urllib.error import URLError,HTTPError

class OllamaError(RuntimeError): 
    pass

# Ollama 서버에 HTTP 요청을 보내서 LLM 응답을 가져오는 역할
def ollama_chat(messages,tools=None):
    base=os.getenv('OLLAMA_URL','http://localhost:11434').rstrip('/')
    payload={'model':os.getenv('OLLAMA_MODEL','qwen2.5:3b'),'messages':messages,'stream':False}
    if tools is not None: 
        payload['tools']=tools
    req=Request(base+'/api/chat',data=json.dumps(payload,ensure_ascii=False).encode('utf-8'),headers={'Content-Type':'application/json'})
    try:
        with urlopen(req,timeout=int(os.getenv('OLLAMA_TIMEOUT','120'))) as res:
            return json.load(res)['message']
    except (URLError,HTTPError,KeyError,ValueError) as exc:
        raise OllamaError(f'Ollama 호출 실패: {exc}. ollama serve 및 모델 설치를 확인하세요.') from exc

# LLM 없이 사용자의 질문을 분석해서 어떤 Tool을 사용할지 정하는 함수
def mock_route(question,registry):
    """For classroom offline testing only; this is NOT LLM reasoning."""
    m=re.search(r'\bP\d{3,}\b',question.upper())
    product_tool='get_item' if 'get_item' in registry else 'get_product'
    if m: 
        return [{'name':product_tool,'arguments':{'product_id':m.group(0)}}]
    if any(w in question for w in ('몇 시','현재 시간','지금 시간','시각')):
        return [{'name':'get_current_time','arguments':{}}]
    expr=re.search(r'(-?\d+(?:\.\d+)?\s*[+*/-]\s*-?\d+(?:\.\d+)?)',question)
    if expr: 
        return [{'name':'calculator','arguments':{'expression':expr.group(1)}}]
    return []

# 이미 실행된 Tool의 결과를 사람이 읽기 좋은 문자열로 변환하는 역할
def format_mock_answer(results,question):
    if not results: 
        return '일반적인 질문이므로 Tool 없이 답변합니다. (Mock 예시)'
    parts=[]
    for item in results:
        r=item['result']
        if 'error' in r:
            parts.append(f"오류: {r['error']}" + (f" (ID: {r['product_id']})" if 'product_id' in r else ''))
        elif 'product_id' in r:
            parts.append(f"{r['product_id']} 제품은 {r['name']}이며 가격은 {r['price']:,}원, 재고는 {r['stock']}개입니다.")
        elif 'current_time' in r: 
            parts.append(f"현재 시간은 {r['current_time']}입니다.")
        else: 
            parts.append(f"계산 결과는 {r.get('result')}입니다.")
    return ' '.join(parts)
