"""Retrieval -> Context -> Generation -> Answer + Sources."""
from .retrieve import retrieve
from .generation import build_context, generate_answer
from .config import NO_ANSWER

def extract_sources(chunks):
    seen, sources = set(), []
    for chunk in chunks:
        key = (chunk['source'], chunk['page'])
        if key not in seen:
            seen.add(key)
            sources.append({'source': chunk['source'], 'page': chunk['page']})
    return sources

def rag_answer(question: str, top_k: int = 3) -> dict:
    if not question.strip():
        return {'question': question, 'answer': '질문을 입력해 주세요.',
                'sources': [], 'context': '', 'retrieved_chunks': []}
    chunks = retrieve(question, top_k=top_k)
    if not chunks:
        return {'question': question, 'answer': NO_ANSWER,
                'sources': [], 'context': '', 'retrieved_chunks': []}
    context = build_context(chunks)
    answer = generate_answer(question, context)
    return {'question': question, 'answer': answer,
            'sources': extract_sources(chunks), 'context': context,
            'retrieved_chunks': chunks}

if __name__ == '__main__':
    result = rag_answer('국내 출장 숙박비는 얼마인가요?')
    print('[Answer]', result['answer'])
    print('[Retrieved Sources]', result['sources'])
