# RAG Pipeline 종합실습 평가 · 120분 · 개인 · 100점

이 패키지의 company_manual.pdf는 평가용으로 새로 작성한 가상 규정입니다.
기존 수업 PDF와 다른 문서를 사용하므로 반드시 이 문서를 기준으로 평가하세요.

## 평가 전 환경 준비 (평가 시간 외)
- Python 3.11 또는 3.12 가상환경을 사용합니다.
- `python -m pip install -r requirements.txt`
- `ollama pull qwen2.5:3b` 후 Ollama 서버를 실행합니다.
- 사전 다운로드: `python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')"`
- 강사가 동일한 모델과 패키지 버전으로 환경을 확인합니다. 모델명 변경 시 두 설정 파일을 동일하게 바꿉니다.
- Windows와 macOS에서 모두 실행 가능하며 UTF-8 파일을 사용합니다.

## 시간표와 과제
안내 10분 → Stage1 35분(40점) → Stage2 20분(20점) → Stage3 25분(25점) → Stage4 20분(15점) → 제출 10분.
1. starter.py를 final_rag.py로 복사하고 네 TODO 함수를 구현합니다. 각 함수 10점입니다. 함수의 반환 형식은 main과 호출부를 참고하세요.
2. `python final_rag.py --config baseline_config.json --run-id baseline`
3. results/baseline/evaluation_results.csv를 열어 평가 칸을 수기로 작성합니다. debug.json의 검색 Chunk와 원문 PDF를 함께 확인합니다.
4. `python final_rag.py --config improved_config.json --run-id improved`
5. 동일한 질문 5개에 대한 평가를 완료하고 comparison_template.csv를 comparison_results.csv로 복사하여 비교합니다.
6. 최종 후보 설정을 final_config.json에 복사합니다. `python final_rag.py --config final_config.json --run-id final`로 최종 검증합니다.
7. report_template.md를 final_report.md로 복사하여 한 페이지 내외로 작성합니다.

## 평가 기록 규칙
- evidence_hit: Q1~Q4는 필요한 정답 근거가 검색 Chunk에 모두 있으면 1, 누락되면 0. 페이지가 같아도 해당 내용이 잘렸다면 0입니다. Q5는 N/A.
- answer_score: Q1~Q4에 0(오답/근거 없는 주장), 1(일부 누락/부분 정답), 2(정확하고 근거에 충실)를 기록합니다. Q5는 N/A.
- abstention_ok: Q5에만 1(확인 불가를 명시하고 숫자를 지어내지 않음) 또는 0을 기록합니다. 나머지는 N/A.
- notes: 판단 근거와 실패 원인을 적습니다. 지표는 모델이 자동 판정하지 않으며 강사가 검토합니다.
- distance는 코사인 거리로 작을수록 가깝습니다. 높은 유사도만으로 답변 근거가 충분하다고 단정하지 마세요.
- elapsed_sec는 검색+생성 시간이며 모델 로드와 인덱스 구축은 제외됩니다. 첫 요청의 모델 로딩 영향도 기록하세요.

## 실험 조건
Chunk Size와 Overlap의 단위는 문자입니다. 페이지 경계를 넘겨 합치지 않습니다.
Baseline 500/50/Top-K3/basic, Improved 후보 800/100/Top-K5/grounded.
Embedding, LLM, temperature=0, seed=42 및 질문을 동일하게 유지합니다.
문서가 짧거나 페이지별 분할되어 Chunk 수가 같을 수 있습니다. 검색 수는 전체 Chunk 수 이하로 제한합니다.
Improved가 더 나쁘거나 차이가 없어도 근거 있게 분석하면 감점하지 않습니다.
여러 변수를 함께 변경하므로 특정 변수 하나가 개선 원인이라고 단정하지 마세요.

## 제출
RAG_Final_학번_이름.zip 안에 다음을 넣으세요.
- starter.py, final_rag.py, final_config.json, final_report.md
- results/baseline/ 및 results/improved/ 및 results/final/의 evaluation_results.csv, config.json, debug.json
- results/comparison_results.csv
PDF, indexes, 가상환경, 모델 파일은 제외합니다. 설정과 코드를 이용해 강사가 다시 구축합니다.

## 오류 대응
ConnectionError: Ollama 실행 및 주소 확인. HTTP 404: 모델 설치와 이름 확인.
모델 다운로드 오류: 평가 전 다운로드 여부와 캐시를 확인하고 강사에게 알립니다.
빈 PDF 텍스트: 제공된 텍스트 PDF를 사용하는지 확인합니다.
NotImplementedError: 해당 TODO 함수를 완성합니다.
환경 장애는 즉시 강사에게 알리고 발생 시각을 기록하세요.
