# Part 1 Mini 실습 — Python Agent를 Graph로 바꿔보자

## 준비
Python 3.10 이상에서 실행합니다.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

## 실행 순서

```bash
python python_agent.py
python langgraph_agent.py
python compare_agents.py
```

## 실습 핵심
- Router Node는 질문을 분류하여 `route`를 State에 기록합니다.
- Conditional Edge는 `route`에 따라 한 경로를 선택합니다.
- 작업 Node는 `answer`를 갱신합니다.
- 모든 경로가 `output` Node를 거쳐 END로 종료합니다.
- LLM Node는 실제 LLM을 호출하지 않는 모의 함수입니다.
- Calculator는 학습 편의를 위해 질문에서 처음 두 숫자를 추출해 덧셈만 수행합니다.

## 확장 문제
1. 문서 사전에 새로운 규정을 추가하세요.
2. 질문을 바꿔 Router의 경로 선택을 확인하세요.
3. 별도의 Tool을 추가한다면 어떤 Node와 Edge가 필요한지 그려보세요.
