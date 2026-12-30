"""Pure Python tools. Product data is a classroom sample, not live inventory."""
import ast
import json
import operator
from datetime import datetime
from pathlib import Path

PRODUCTS = json.loads((Path(__file__).resolve().parents[1] / 'data' / 'products.json').read_text(encoding='utf-8'))
OPS = {ast.Add:operator.add, ast.Sub:operator.sub, ast.Mult:operator.mul, ast.Div:operator.truediv, ast.FloorDiv:operator.floordiv, ast.Mod:operator.mod}

def calculator(expression: str) -> dict:
    """Evaluate a restricted arithmetic expression without eval()."""
    def compute(node, depth=0):
        if depth > 20: raise ValueError('Expression too complex')
        if isinstance(node, ast.Constant) and type(node.value) in (int,float): return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](compute(node.left,depth+1),compute(node.right,depth+1))
        if isinstance(node, ast.UnaryOp) and isinstance(node.op,(ast.UAdd,ast.USub)):
            value=compute(node.operand,depth+1)
            return value if isinstance(node.op,ast.UAdd) else -value
        raise ValueError('Only arithmetic expressions are supported')
    if not isinstance(expression,str) or len(expression)>100: raise ValueError('Invalid expression')
    try:
        result=compute(ast.parse(expression,mode='eval').body)
        if abs(result)>1e15: raise ValueError('Result too large')
        return {'expression':expression,'result':result}
    except (SyntaxError,ZeroDivisionError,OverflowError,TypeError,ValueError) as exc:
        return {'error':str(exc),'expression':expression}

def get_current_time() -> dict:
    return {'current_time':datetime.now().astimezone().isoformat(timespec='seconds')}

def get_product(product_id: str) -> dict:
    product_id = str(product_id).upper().strip()
    return dict(PRODUCTS[product_id]) if product_id in PRODUCTS else {'error':'Product not found','product_id':product_id}
