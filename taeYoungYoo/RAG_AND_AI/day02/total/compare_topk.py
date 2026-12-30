from src.rag import rag_answer

question = '국내 출장 숙박비는 얼마인가요?'
for top_k in (1, 3, 5):
    result = rag_answer(question, top_k=top_k)
    print(f'\n=== Top-K {top_k} ===')
    print(result['answer'])
    print('검색 Chunk 수:', len(result['retrieved_chunks']))
    print('출처:', result['sources'])
