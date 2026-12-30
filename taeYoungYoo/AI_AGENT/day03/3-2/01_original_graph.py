from common import build_graph, initial_state

if __name__ == '__main__':
    print('=== 기본 순서: input → process → answer ===')
    result = build_graph(changed=False).invoke(initial_state())
    print('최종 답변:', result['answer'])
    print('최종 State:', result)
