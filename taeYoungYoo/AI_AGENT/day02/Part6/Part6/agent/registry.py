"""Tool definitions and their executable functions."""
from dataclasses import dataclass
from typing import Callable
from .tools import calculator, get_current_time, get_product

@dataclass(frozen=True)
class ToolSpec:
    name: str
    description: str
    parameters: dict
    function: Callable


def build_registry(rename_product=False):
    product_name='get_item' if rename_product else 'get_product'
    specs=[
        ToolSpec('calculator','수식을 정확하게 계산합니다. 계산 질문에 사용합니다.',{'type':'object','properties':{'expression':{'type':'string','description':'계산할 산술식 (예: 123 + 456)'}},'required':['expression'],'additionalProperties':False},calculator),
        ToolSpec('get_current_time','현재 로컬 시간을 조회합니다. 현재 시각 질문에 사용합니다.',{'type':'object','properties':{},'additionalProperties':False},get_current_time),
        ToolSpec(product_name,'제품 ID로 제품명, 가격, 재고, 설명을 조회합니다.',{'type':'object','properties':{'product_id':{'type':'string','description':'제품 ID (예: P002)'}},'required':['product_id'],'additionalProperties':False},get_product),
    ]
    return {s.name:s for s in specs}

def tool_definitions(registry):
    return [{'type':'function','function':{'name':s.name,'description':s.description,'parameters':s.parameters}} for s in registry.values()]

def dispatch(registry,tool_name,arguments):
    if tool_name not in registry:
        return {'error':'Unknown tool','tool_name':tool_name}
    if not isinstance(arguments,dict):
        return {'error':'Arguments must be a JSON object','tool_name':tool_name}
    spec=registry[tool_name]
    schema=spec.parameters
    required=schema.get('required',[])
    missing=[k for k in required if k not in arguments]
    if missing: return {'error':'Missing required parameters','missing':missing}
    extra=set(arguments)-set(schema.get('properties',{}))
    if extra: return {'error':'Unexpected parameters','extra':sorted(extra)}
    for key,value in arguments.items():
        if schema['properties'][key].get('type')=='string' and not isinstance(value,str):
            return {'error':'Invalid parameter type','parameter':key,'expected':'string'}
    try:
        return spec.function(**arguments)
    except Exception as exc:
        return {'error':'Tool execution failed','detail':str(exc)}
