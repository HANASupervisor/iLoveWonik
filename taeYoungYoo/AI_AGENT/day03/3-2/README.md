# Mini 실습 ② — Edge 연결 순서 변경하기

## 목표
동일한 Node/State를 사용하면서 Edge 연결만 변경해 실행 순서와 데이터 의존성을 비교합니다.

## 설치
Python 3.10 이상 환경에서:

```bash
python -m pip install -r requirements.txt
```

## 실행
```bash
python 01_original_graph.py
python 02_changed_graph.py
python 03_dependency_check.py
python 04_compare_workflows.py
```

`04_compare_workflows.py`는 `results/workflow_comparison.csv`를 생성합니다.

## 관찰
- 기본 경로: input → process → answer, context가 생성된 후 answer에 반영됨
- 변경 경로: input → answer → process, answer가 초기 빈 context를 사용함
- 최종 State에 context가 존재하더라도 이미 생성한 answer가 자동으로 다시 계산되지는 않음

## 학습 질문
1. Edge를 변경해도 Node 함수가 동일한가?
2. 최종 State의 context가 채워졌는데 answer가 부정확한 이유는?
3. 실무에서는 어떤 순서로 연결해야 하는가?

> 이 예제는 LLM이나 문서 검색을 수행하지 않는 LangGraph 구조 학습용입니다.
