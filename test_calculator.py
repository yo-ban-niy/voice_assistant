import unittest

from calculator import calculate


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(calculate(2, 3, "+"), 5)

    def test_subtract(self):
        self.assertEqual(calculate(10, 4, "-"), 6)

    def test_multiply(self):
        self.assertEqual(calculate(6, 7, "*"), 42)

    def test_divide(self):
        self.assertEqual(calculate(8, 2, "/"), 4)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            calculate(8, 0, "/")

    def test_unknown_operation(self):
        with self.assertRaises(ValueError):
            calculate(8, 2, "%")


if __name__ == "__main__":
    unittest.main()
