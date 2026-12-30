from common import build_graph, initial_state

if __name__ == '__main__':
    print('=== 변경 순서: input → answer → process ===')
    # 
    result = build_graph(changed=True).invoke(initial_state())
    print('최종 답변:', repr(result['answer']))
    print('최종 context:', repr(result['context']))
    print('최종 State:', result)
    print('주의: Answer가 Process보다 먼저 실행되어 초기 빈 context를 사용했습니다.')
