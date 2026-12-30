from src.retrieve import retrieve
from src.generation import build_context, generate_answer

question = '국내 출장 숙박비는 얼마인가요?'
chunks = retrieve(question, top_k=3)
context = build_context(chunks)
print('[Context]\n', context)
print('\n[Answer]\n', generate_answer(question, context))
