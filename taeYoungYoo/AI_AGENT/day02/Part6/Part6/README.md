# AI Agent Day 1 — Part 6 Multi-Tool Mini Labs

Python 3.10+ / Ollama / Tool Registry / Generic Dispatch

## 준비

1. Ollama 설치 후 서버 실행: `ollama serve` (이미 서비스로 실행 중이면 생략)
2. 별도 터미널에서 모델 준비: `ollama pull qwen2.5:3b`
3. 이 폴더(`part6_multi_tool`)에서 명령 실행
4. macOS/Linux: `export OLLAMA_MODEL=qwen2.5:3b` / Windows PowerShell: `$env:OLLAMA_MODEL='qwen2.5:3b'`

**Ollama의 tool calling을 지원하는 모델이 필요합니다.** 모델별 지원 및 출력 품질은 다를 수 있습니다. 이 예제는 `/api/chat`의 native `tools` 필드를 사용합니다.

## 실습 실행

```bash
python -m exercises.mini_01_product_lookup
python -m exercises.mini_02_invalid_product
python -m exercises.mini_03_registry_expand
python -m exercises.mini_04_rename_tool
python -m exercises.mini_05_routing_check
```

### Ollama 없이 구조 확인 (Mock)

macOS/Linux:
```bash
export AGENT_MODE=mock
python -m exercises.mini_05_routing_check
```

Windows PowerShell:
```powershell
$env:AGENT_MODE='mock'
python -m exercises.mini_05_routing_check
```

Mock은 키워드와 정규식 기반으로 미리 정의된 질문을 분류하며, **LLM Routing이 아닙니다**. 실제 LLM 동작을 확인하려면 `AGENT_MODE=ollama`로 실행하세요.

## 테스트

```bash
python -m unittest discover -s tests -v
```

## 파일 설명

- `agent/tools.py`: Calculator, Current Time, Product Lookup (products.json 읽기)
- `agent/registry.py`: Tool Schema, Registry, Generic Dispatch
- `agent/llm.py`: Ollama HTTP 호출 및 Mock Router
- `agent/pipeline.py`: Routing → Dispatch → 결과 반환 → 최종 답변
- `exercises/mini_01...05...py`: 각 실습 독립 실행 파일
- `data/products.json`: 교육용 가상 제품 데이터
- `tests/test_agent.py`: 단위 테스트

## 실습 포인트

1. P002 조회 시 모니터, 350,000원, 재고 8개가 반환되는지 확인
2. P999 조회 시 `Product not found` 오류가 반환되는지 확인
3. Registry에 3개의 Tool이 있는지 확인
4. Tool 외부 이름을 `get_item`으로 변경해도 내부 `get_product()` 함수를 실행할 수 있는지 확인
5. 4가지 질문의 Tool Routing 결과가 기대와 일치하는지 확인

## 주의사항

- 제품 데이터는 예시이며 실제 가격/재고 정보가 아닙니다.
- 현재 시간은 코드를 실행하는 컴퓨터의 로컬 시간입니다.
- `.env.example`은 설정 참고용이며 자동으로 로드되지 않습니다. 환경변수를 셸에 직접 지정하세요.
- Ollama native tool calling의 결과는 모델별로 달라질 수 있습니다.
- 이 프로젝트는 교육용으로 단일 응답에서 반환된 Tool 호출을 실행합니다. 복잡한 반복 호출/병렬 실행 제어, 인증, 운영 환경 보안 검증은 별도 확장이 필요합니다.
- 함수 호출 전 파라미터의 필수 여부, 타입 및 허용된 이름을 검사합니다. `calculator`는 `eval()` 대신 제한된 AST 연산을 사용합니다.
