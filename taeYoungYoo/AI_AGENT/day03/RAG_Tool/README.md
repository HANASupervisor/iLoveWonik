# AI Agent Day 2 — Part 4: Document Search Tool

## 목적
교육생이 검색 함수, Agent Tool 인터페이스, Arguments 전달 및 Tool Result를 구분하고 직접 실행합니다.

## 1. 기본 실습 (외부 패키지 불필요)
프로젝트 루트에서:
```bash
python document_search_tool.py
python -m unittest discover -s tests -v
```
macOS/Linux에서 필요하면 `python3`을 사용합니다.

## 2. 파일 구성
- `document_search_tool.py`: 장표 25~29 통합 실행
- `src/document_search.py`: 키워드 검색과 document_search 함수
- `src/tool_runner.py`: Tool 이름 확인과 Arguments 전달
- `src/tool_definition.py`: 함수 호출용 JSON Schema 예제
- `data/documents.json`: 가상 회사 규정 3건
- `data/questions.json`: 테스트 질문 4건
- `data/사내규정_교육용.pdf`: 교육용 예제 PDF (실제 회사 규정 아님)
- `tests/`: 기본 검색/예외 테스트
- `src/rag_search.py`, `rag_demo.py`: 선택 실습 Chroma 의미검색


## 3. 선택 확장: Chroma + Sentence Transformers
```bash
python -m pip install -r requirements-rag.txt
python rag_demo.py
```
첫 실행 시 임베딩 모델 다운로드에 인터넷 연결이 필요할 수 있습니다. PDF 파일은 학습용 자료로 제공되며, 확장 예제는 동일 내용의 JSON을 인덱싱합니다. PDF 직접 로딩은 추가 구현 과제입니다.

## 4. 범위와 주의
기본 예제의 Tool 호출 정보는 LLM이 자동 생성한 것이 아니라 Python에서 직접 작성합니다. 최종 LLM 답변 생성과 자동 Routing은 포함하지 않습니다. 키워드 검색은 문장 의미를 이해하지 못하며 첫 번째 일치 항목만 반환합니다. 예제 규정과 수치는 실제 회사 정책이 아닙니다.
