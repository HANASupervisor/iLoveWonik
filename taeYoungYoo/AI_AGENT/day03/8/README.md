# 회사 규정 Q&A Application (교육용)

## 구성
- `app.py`: Streamlit UI
- `agent.py`: 질문 → 검색 Tool → Observation → 최종 답변
- `search_tool.py`: TF-IDF 문자 n-gram 규정 검색
- `llm_client.py`: Ollama LLM 호출
- `data/company_policies.json`: 가상의 회사 규정 8건
- `tests/test_search.py`: 검색 및 예외 처리 테스트

## 설치 및 실행
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
ollama pull qwen2.5:3b
ollama serve  # 이미 Ollama가 실행 중이면 생략
streamlit run app.py
```

DNS
elastic네트워크 세팅

## 테스트
```bash
python -m pytest -q
```

## 질문 예시
- 연차휴가는 어떻게 신청하나요?
- 출장비 정산은 언제까지 하나요?
- 비밀번호가 유출된 것 같으면 어떻게 하나요?
- 사내 노트북이 고장 나면 어디에 문의하나요?

## 주의사항
- 가상 규정 데이터입니다. 실제 기업의 정책이나 법률 기준으로 사용하지 마세요.
- 검색 유사도 점수는 사실성 보증이 아닙니다. 검색된 규정이 질문과 관련 있는지 확인해야 합니다.
- 실제 사내 문서를 사용하려면 권한 확인, 접근 통제, 개인정보/기밀정보 처리 정책을 별도로 설계해야 합니다.
- 이 실습은 검색 Tool을 항상 호출하는 단일 Tool Agent이며, 복수 Tool 선택은 확장 과제입니다.
