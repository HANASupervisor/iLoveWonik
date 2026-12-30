import unittest
from src.document_search import document_search
from src.tool_runner import execute_tool

class DocumentSearchTests(unittest.TestCase):
    def test_vacation(self):
        self.assertIn("연차휴가", document_search("연차휴가 규정"))
    def test_expense(self):
        self.assertIn("출장비", document_search("출장비 정산"))
    def test_security(self):
        self.assertIn("정보보안", document_search("정보보안 지침"))
    def test_no_result(self):
        self.assertEqual("관련 문서를 찾을 수 없습니다.", document_search("사내 식당 메뉴"))
    def test_tool_arguments(self):
        result = execute_tool({"tool":"document_search","arguments":{"query":"연차휴가 규정"}})
        self.assertIn("연차휴가",result)
    def test_unknown_tool(self):
        with self.assertRaises(ValueError):
            execute_tool({"tool":"calculator","arguments":{"query":"연차휴가"}})
    def test_invalid_arguments(self):
        with self.assertRaises(ValueError):
            execute_tool({"tool":"document_search","arguments":{"query":"연차휴가","extra":1}})

if __name__ == "__main__":
    unittest.main()
