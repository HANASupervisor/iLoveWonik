# Mini 실습 ① — Simple Graph 완성

## 목표
LangGraph의 State, Node, Edge, START/END, compile(), invoke()를 사용하여 순차 실행 Graph를 구성합니다.

## 실행 환경
Python 3.10 이상 권장. LLM이나 API Key는 필요하지 않습니다.

## 설치 및 실행
```bash
python -m pip install -r requirements.txt
python simple_graph.py
```

## 학습 포인트
- Node는 State를 입력받고 갱신할 값만 딕셔너리로 반환합니다.
- Edge는 다음 Node의 실행 경로를 정의합니다.
- State는 Node 사이에서 공유되는 데이터를 보관합니다.
- START에서 시작하여 input → process → answer → END 순서로 실행합니다.

## 추가 확인
1. initial_state의 question을 다른 문장으로 바꾸고 다시 실행해 보세요.
2. process_node에서 context 문자열을 바꾸고 최종 answer가 어떻게 달라지는지 확인하세요.
3. Edge 순서를 변경할 때는 Node 사이의 데이터 의존성도 함께 확인하세요.
