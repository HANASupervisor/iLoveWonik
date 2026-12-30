# Mini 실습 ① — 첫 번째 LangGraph Node 실행

## 학습 목표
Python Function을 LangGraph Node로 등록하고 `START → hello → END` 그래프를 실행합니다.

## 준비 환경
- Python 3.11 이상
- 인터넷 연결 (최초 설치 시)

## 설치
```bash
python -m pip install -r requirements.txt
```

## 실행
```bash
python part2_first_node.py
```

## 예상 출력
```text
[Hello Node 실행]
입력 질문: AI Agent란?

[최종 State]
{'question': 'AI Agent란?', 'answer': '입력한 질문: AI Agent란?'}
```

## 확인 사항
1. `AgentState`가 `question`과 `answer` 필드를 정의하는지 확인합니다.
2. `hello_node()`가 State에서 `question`을 읽는지 확인합니다.
3. Node는 전체 State가 아니라 변경할 `answer` 값만 반환합니다.
4. `add_node()`는 함수를 등록하고 `add_edge()`는 실행 순서를 연결합니다.
5. `compile()`로 실행 가능한 Graph를 만든 뒤 `invoke()`로 실행합니다.

## 선택 실습
`question`을 `LangGraph란?`으로 바꾼 뒤 다시 실행해 보세요.

## 문제 해결
- `ModuleNotFoundError: No module named 'langgraph'`: 현재 Python 환경에서 `python -m pip install -r requirements.txt`를 실행합니다.
- IDE에서 실행이 안 되면 IDE의 Python 인터프리터와 설치에 사용한 Python 환경이 같은지 확인합니다.
