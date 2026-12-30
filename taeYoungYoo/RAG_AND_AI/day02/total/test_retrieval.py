from src.retrieve import retrieve

question = '국내 출장 숙박비는 얼마인가요?'
for i, chunk in enumerate(retrieve(question, top_k=3), start=1):
    print(f"\n[Chunk {i}] {chunk['source']} p.{chunk['page']} distance={chunk['distance']:.4f}")
    print(chunk['content'][:250])
