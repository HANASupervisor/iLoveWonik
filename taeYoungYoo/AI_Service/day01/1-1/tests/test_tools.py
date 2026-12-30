import unittest
from src.tools import calculator

class CalculatorTests(unittest.TestCase):
    def test_multiply(self):
        self.assertEqual(calculator(125, 30, "*"), 3750)
    def test_add(self):
        self.assertEqual(calculator(25, 17, "+"), 42)
    def test_divide(self):
        self.assertEqual(calculator(10, 2, "/"), 5)
    def test_zero_division(self):
        with self.assertRaises(ValueError):
            calculator(10, 0, "/")
    def test_invalid_operator(self):
        with self.assertRaises(ValueError):
            calculator(1, 2, "%")

if __name__ == "__main__":
    unittest.main()
