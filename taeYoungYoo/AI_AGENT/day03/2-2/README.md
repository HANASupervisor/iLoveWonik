# Part 2 — Mini 실습 ②: Node 동작 변경하기

## 목표
기존 START → hello → END Graph 구조를 유지하면서 Python Node 함수의 답변 로직을 변경하고, 입력 질문을 바꿔 결과를 비교합니다. LLM과 API Key는 필요하지 않습니다.

## 환경
Python 3.11 이상, LangGraph. `requirements.txt`에 지정된 범위 내 버전을 사용합니다.

```bash
python -m pip install -r requirements.txt
python 2-1_original_node.py
python 2-2_modified_node.py
python 2-3_change_question.py
python 2-4_compare_results.py
```

## 파일별 내용
- `2-1_original_node.py`: 기존 Node, `입력한 질문: ...` 출력
- `2-2_modified_node.py`: 수정 Node, `안녕하세요! '...' 질문을 받았습니다.` 출력
- `2-3_change_question.py`: 동일 Graph에 서로 다른 세 질문 입력
- `2-4_compare_results.py`: 동일한 질문을 기존/수정 Node로 각각 처리하여 결과 비교

## 교육 포인트
- 함수의 로직을 바꾸면 답변이 바뀌지만 Graph의 Edge 구조는 같습니다.
- `graph.invoke()`는 입력 State를 전달하고 업데이트된 최종 State를 반환합니다.
- 기존에 compile한 Graph가 실행 중에 자동으로 함수 수정사항을 반영하는 것은 아닙니다. 수정한 소스를 다시 실행하여 Graph를 새로 구성하고 compile합니다.
- 이번 실습은 Node 하나만 사용합니다. 여러 Node를 연결하는 과정은 다음 Part에서 다룹니다.
