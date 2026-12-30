from agent import build_app

def main():
    app = build_app()
    print('RAG/LLM Agent 실행 (종료: q)')
    while True:
        question = input('\n질문> ').strip()
        if question.lower() in {'q', 'quit', 'exit'}:
            break
        if not question:
            continue
        try:
            result = app.invoke({'question': question, 'context': '', 'sources': [], 'answer': ''})
            print('\n[최종 답변]\n' + result['answer'])
            print('\n[검색 문서]')
            for i, doc in enumerate(result['sources'], 1):
                meta = doc['metadata']
                print(f'{i}. {meta.get("source", "미상")} / {meta.get("section", "미상")} (거리: {doc["distance"]:.4f})')
        except Exception as exc:
            print(f'실행 오류: {exc}')
            print('DB 준비, Ollama 서버/모델, 패키지 설치를 확인하세요.')

if __name__ == '__main__':
    main()
