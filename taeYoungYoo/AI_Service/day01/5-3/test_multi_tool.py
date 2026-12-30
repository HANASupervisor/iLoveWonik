import unittest
from calculator import calculator
from product_tool import product_lookup
from document_tool import document_search

class TestMultiTool(unittest.TestCase):
    def test_calculator(self):
        self.assertEqual(calculator(10, 5, "mul")["result"], 50)
    def test_product_lookup(self):
        self.assertEqual(product_lookup("P001")["price"], 25000)
    def test_document_search(self):
        self.assertGreater(document_search("무선 마우스")["count"], 0)
    def test_product_not_found(self):
        self.assertEqual(product_lookup("P999")["status"], "error")
    def test_divide_by_zero(self):
        self.assertEqual(calculator(10, 0, "div")["status"], "error")
    def test_tool_chaining(self):
        product = product_lookup("P001")
        self.assertAlmostEqual(calculator(product["price"], 1.1, "mul")["result"], 27500)

if __name__ == "__main__":
    unittest.main()
