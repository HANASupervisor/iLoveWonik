# PDF 기반 RAG Q&A Mini Project — 장표 22~27

교육용 가상 PDF 2종을 포함한 Python + PyPDF + Sentence Transformers + Chroma + Ollama 통합 실습입니다.

## 1. 준비

Python 3.10 이상 권장. 프로젝트 루트에서 다음 명령을 실행합니다.

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

[Ollama](https://ollama.com/download) 설치 후 모델을 받습니다.

```bash
ollama pull gemma3:1b
ollama list
```

Ollama가 자동 실행되지 않은 환경에서는 별도 터미널에서 `ollama serve`를 실행합니다. Embedding 모델은 첫 실행 시 Hugging Face에서 다운로드되므로 인터넷이 필요합니다.

## 2. 실행 순서

```bash
python check_environment.py
python run_indexing.py
python check_index.py
python test_retrieval.py
python test_generation.py
python test_rag.py
python cli_app.py
python test_rag_quality.py
python compare_topk.py
python compare_chunk_size.py
```

**필수:** `python run_indexing.py`를 먼저 실행하여 `db/company_chroma`를 생성하세요. 재실행하면 Collection을 초기화하고 PDF 2종을 다시 색인합니다. `run_indexing.py`는 `data/*.pdf`를 모두 읽습니다.

## 3. 프로젝트 구성

| 경로 | 설명 |
|---|---|
| `data/사내규정.pdf` | 출장비, 정산, 휴가, 정보보안 가상 규정 |
| `data/제품설명서.pdf` | 스마트센서 S100, 데이터허브 H200 가상 제품 |
| `src/indexing.py` | PDF Loading → Chunking → Embedding → Chroma 저장 |
| `src/retrieve.py` | 질문 Embedding → Chroma Top-K 검색 |
| `src/generation.py` | Context 구성 및 Ollama Generation |
| `src/rag.py` | `rag_answer()` 통합 함수 |
| `cli_app.py` | 반복 질문·종료·답변·출처 출력 |
| `test_rag_quality.py` | 질문별 출력 및 CSV 결과 저장 |
| `compare_topk.py` | Top-K 1/3/5 비교 |
| `compare_chunk_size.py` | Chunk Size 300/600/1000 비교 |
| `results/rag_quality_results.csv` | 실행 후 생성되는 평가 기록표 |

## 4. 주요 설정

`src/config.py`에 통합 관리합니다.

- Chunk Size: 600 / Overlap: 100
- Embedding: `snunlp/KR-SBERT-V40K-klueNLI-augSTS`
- Chroma 경로: `db/company_chroma`
- Collection: `company_docs`
- LLM: `gemma3:1b`
- 페이지 번호: 1부터 시작하는 PDF 페이지 기준

## 5. 질문 예시

- 국내 출장 숙박비는 얼마인가요?
- 출장 시 호텔 비용 지원 한도는 얼마인가요?
- 출장비는 어떻게 정산하나요?
- 출장 전에 승인이 필요한가요?
- 스마트센서 S100의 보증 기간은?
- 데이터허브 H200은 몇 대의 센서를 연결할 수 있나요?
- 자동차 구입비를 지원하나요?

## 6. 결과 평가 주의사항

- `Sources`는 검색된 문서 목록이며, 최종 답변의 모든 직접 근거를 보증하지 않습니다.
- 검색 결과가 있더라도 답변할 근거가 없을 수 있습니다. Prompt만으로 완벽한 답변 보류를 보장하지 않습니다.
- `distance`는 코사인 거리입니다. 값이 작을수록 유사한 경향이 있지만 고정된 정확도 점수가 아닙니다.
- 질문별 정답·출처는 원본 PDF와 비교해 **사람이 평가**합니다. CSV의 `*_pass` 칸은 비워 둡니다.
- 이 자료의 회사 정책과 제품 사양은 모두 **교육용 가상 정보**입니다.

## 7. 흔한 오류

- Collection not found → `python run_indexing.py` 먼저 실행
- Ollama 연결 실패 → Ollama 실행 상태 및 `ollama list` 확인
- 모델 로딩 실패 → 인터넷 및 모델명 확인
- PDF 추출 내용 없음 → 스캔 이미지 PDF인지 확인
- 최초 실행 지연 → Embedding 모델 다운로드 / Ollama 모델 로딩 때문일 수 있음
