"""Question → Tool → Observation → Final Answer 파이프라인."""
from search_tool import PolicySearch
from llm_client import generate_answer, DEFAULT_MODEL

_search = PolicySearch()


def agent_pipeline(question: str, model: str = DEFAULT_MODEL) -> dict:
    question = question.strip()
    if not question:
        return {"answer": "질문을 입력해 주세요.", "observation": [], "logs": ["빈 질문"]}

    logs = [f"[1] 사용자 질문: {question}", "[2] Tool 선택: search_company_policy"]
    observation = _search.search(question)
    logs.append(f"[3] Tool 실행: 검색 결과 {len(observation)}건")
    if observation:
        logs.append("[4] Observation: " + ", ".join(p["id"] for p in observation))
    else:
        logs.append("[4] Observation: 관련 규정 없음")
    answer = generate_answer(question, observation, model=model)
    logs.append("[5] Final Answer 생성 완료")
    return {"answer": answer, "observation": observation, "logs": logs}
