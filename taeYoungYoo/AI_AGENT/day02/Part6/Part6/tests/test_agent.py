import unittest
from AI_AGENT.day02.Part6.Part6.agent.tools import calculator,get_product
from AI_AGENT.day02.Part6.Part6.agent.registry import build_registry,dispatch
from AI_AGENT.day02.Part6.Part6.agent.pipeline import run_agent

class TestAgent(unittest.TestCase):
    def test_product(self): self.assertEqual(get_product('P002')['price'],350000)
    def test_missing(self): self.assertEqual(get_product('P999')['error'],'Product not found')
    def test_calculator(self): self.assertEqual(calculator('123 + 456')['result'],579)
    def test_safe_calculator(self): self.assertIn('error',calculator('__import__("os").system("echo bad")'))
    def test_registry(self): self.assertEqual(len(build_registry()),3)
    def test_rename(self):
        reg=build_registry(True)
        self.assertIn('get_item',reg)
        self.assertEqual(dispatch(reg,'get_item',{'product_id':'P002'})['stock'],8)
    def test_unknown_tool(self): self.assertEqual(dispatch(build_registry(),'bad',{})['error'],'Unknown tool')
    def test_missing_parameter(self): self.assertEqual(dispatch(build_registry(),'get_product',{})['error'],'Missing required parameters')
    def test_mock_routing(self):
        cases=[('123 + 456은?', 'calculator'),('지금 몇 시인가요?', 'get_current_time'),('P002 제품 정보를 알려주세요.', 'get_product'),('P999 제품 정보를 알려주세요.', 'get_product')]
        for q,expected in cases:
            with self.subTest(q=q): self.assertEqual(run_agent(q,mode='mock')['selected_tools'][0]['name'],expected)
    def test_no_tool(self): self.assertEqual(run_agent('안녕하세요',mode='mock')['selected_tools'],[])
if __name__=='__main__': unittest.main()
