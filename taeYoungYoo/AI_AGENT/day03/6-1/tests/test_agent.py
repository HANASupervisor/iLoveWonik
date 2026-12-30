from unittest.mock import patch
from agent import build_app

def test_graph_connects_rag_and_llm():
    fake_docs = [{'content': '연차 15일', 'metadata': {'source': 'test.txt', 'section': '휴가'}, 'distance': 0.1}]
    with patch('agent.document_search', return_value=fake_docs), patch('agent.call_llm', return_value='연차는 15일입니다. [문서 1]') as mocked_llm:
        result = build_app().invoke({'question': '연차는?', 'context': '', 'sources': [], 'answer': ''})
    assert '연차 15일' in result['context']
    assert result['answer'] == '연차는 15일입니다. [문서 1]'
    mocked_llm.assert_called_once()

def test_empty_retrieval_skips_llm():
    with patch('agent.document_search', return_value=[]), patch('agent.call_llm') as mocked_llm:
        result = build_app().invoke({'question': '없는 규정은?', 'context': '', 'sources': [], 'answer': ''})
    assert result['answer'] == '제공된 문서에서 확인할 수 없습니다.'
    mocked_llm.assert_not_called()
