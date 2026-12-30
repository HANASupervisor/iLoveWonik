from search_tool import PolicySearch
from agent import agent_pipeline


def test_annual_leave_search():
    results = PolicySearch().search("연차휴가는 어떻게 신청하나요?")
    assert results and results[0]["id"] == "HR-001"


def test_empty_query():
    assert PolicySearch().search("   ") == []


def test_no_result(monkeypatch):
    import agent
    monkeypatch.setattr(agent._search, "search", lambda q: [])
    result = agent_pipeline("회사에 없는 정책 질문")
    assert "찾지 못했습니다" in result["answer"]
