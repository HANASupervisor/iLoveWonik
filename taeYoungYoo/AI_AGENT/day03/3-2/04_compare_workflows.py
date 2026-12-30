# 이 코드의 목적: AI Agent를 구성하는 여러 작업 사이의 데이터 의존 관계를 이해하고, 노드 실행 순서를 올바르게 설계해야 한다

# 1. 필요한 모듈 및 함수 불러오기
import csv

# Path: 파일 및 폴더 경로를 관리하기 위한 클래스
from pathlib import Path

# common.py에서 정의한 함수 가져오기
# build_graph(): changed 값에 따라 그래프를 생성하고 컴파일하여 반환
# initial_state(): 그래프 실행에 필요한 초기 State를 반환
from common import build_graph, initial_state


def main():
    # 2. 그래프 실행 결과를 저장할 빈 리스트 생성
    # original과 changed의 결과를 딕셔너리로 저장할 예정
    rows = []

    # 따라서 아래 for문은 총 2번 반복된다.
    for label, changed, sequence in [
        ('original', False, 'input → process → answer'),
        ('changed', True, 'input → answer → process'),
    ]:
        # 이러면 첫번째 순회에서 label='original', changed='False', sequence='input → process → answer'
        # 두번째 순회에서 label='changed', changed=True, sequence='input → answer → process'
        print(f'\n=== {label} ===')
        # 그래프 실행
        result = build_graph(changed).invoke(initial_state())
        
        # [테스트 목적]
        # answer_node는 context + " / 처리 완료"라는 규칙으로 답변을 생성함.
        # 따라서 최종 context를 기준으로 올바른 answer 값을 직접 계산함.
        # LLM의 예측값이 아니라 개발자가 정의한 기대 결과임.
        expected = f"{result['context']} / 처리 완료"

        # 실제 생성된 answer가 기대 결과와 같은지 검사함.
        #
        # original: process → answer 순서이므로 True
        # changed: answer → process 순서이므로 False
        #
        # 즉, 노드 실행 순서를 변경했을 때
        # 데이터 의존 관계가 깨지는지 확인하기 위한 검증임.
        correct = result['answer'] == expected
        print('실행 경로:', sequence)
        print('최종 답변:', repr(result['answer']))
        print('최종 context:', repr(result['context']))
        print('의존 관계 충족:', correct)
        rows.append({'workflow':label,'execution_order':sequence,
                     'context':result['context'],'answer':result['answer'],
                     'dependency_satisfied':correct})

    # 아웃풋 경로 찍고 저장
    output = Path(__file__).parent / 'results' / 'workflow_comparison.csv'
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print('\nCSV 저장:', output)

if __name__ == '__main__':
    main()
