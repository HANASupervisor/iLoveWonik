from src.rag import rag_answer

def print_result(result):
    print('\n' + '-' * 60)
    print('[Answer]')
    print(result['answer'])
    print('\n[Retrieved Sources]')
    sources = result.get('sources', [])
    if not sources:
        print('검색된 참고 문서가 없습니다.')
    for i, source in enumerate(sources, start=1):
        print(f"{i}. {source['source']} (p.{source['page']})")
    print('-' * 60)

def main():
    print('=' * 60)
    print('PDF 기반 RAG Q&A 시스템')
    print('교육용 가상 회사 문서를 기반으로 답변합니다.')
    print('종료하려면 exit, quit 또는 종료를 입력하세요.')
    print('=' * 60)
    while True:
        try:
            question = input('\n질문을 입력하세요: ').strip()
        except (EOFError, KeyboardInterrupt):
            print('\nRAG Q&A 시스템을 종료합니다.')
            break
        if question.lower() in {'exit', 'quit', '종료'}:
            print('RAG Q&A 시스템을 종료합니다.')
            break
        if not question:
            print('질문을 입력해 주세요.')
            continue
        try:
            print('관련 문서를 검색하고 답변을 생성합니다...')
            print_result(rag_answer(question, top_k=3))
        except Exception as exc:
            print('RAG 실행 중 오류가 발생했습니다:', exc)
            print('Indexing, Ollama 실행 상태와 패키지 설치를 확인하세요.')

if __name__ == '__main__':
    main()
