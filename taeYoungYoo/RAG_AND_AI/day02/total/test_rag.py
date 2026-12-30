from src.rag import rag_answer

result = rag_answer('국내 출장 숙박비는 얼마인가요?', top_k=3)
print('[Question]', result['question'])
print('[Answer]', result['answer'])
print('[Retrieved Sources]', result['sources'])
