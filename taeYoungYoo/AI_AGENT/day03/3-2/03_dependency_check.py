from common import build_graph

if __name__ == '__main__':
    # 기존 TypedDict의 context는 str이므로 키를 유지하고 빈 값으로 시작합니다.
    state = {'question':'회사의 휴가 규정은?', 'context':'', 'answer':''}
    print('=== 데이터 의존성 확인 ===')
    print('Answer 실행 전 context:', repr(state['context']))
    result = build_graph(changed=True).invoke(state)
    print('최종 답변:', repr(result['answer']))
    print('최종 context:', repr(result['context']))
    print('설명: 실행 오류가 없어도 처리 순서가 잘못되면 결과가 부정확할 수 있습니다.')
