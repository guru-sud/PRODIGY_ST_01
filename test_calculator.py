import unittest
from calculator import add, subtract, multiply, divide

class TestCalculator(unittest.TestCase):

    # ✅ ADDITION TESTS
    def test_TC001_add_positive(self):
        self.assertEqual(add(5, 3), 8)

    def test_TC002_add_negative(self):
        self.assertEqual(add(-5, -3), -8)

    def test_TC003_add_decimal(self):
        self.assertAlmostEqual(add(1.5, 2.3), 3.8)

    def test_TC012_add_zero(self):
        self.assertEqual(add(42, 0), 42)

    def test_TC013_add_large(self):
        self.assertEqual(add(999999, 1), 1000000)

    # ✅ SUBTRACTION TESTS
    def test_TC004_subtract_positive(self):
        self.assertEqual(subtract(10, 4), 6)

    def test_TC005_subtract_negative_result(self):
        self.assertEqual(subtract(3, 7), -4)

    # ✅ MULTIPLICATION TESTS
    def test_TC006_multiply_positive(self):
        self.assertEqual(multiply(6, 7), 42)

    def test_TC007_multiply_negative(self):
        self.assertEqual(multiply(6, -3), -18)

    def test_TC008_multiply_zero(self):
        self.assertEqual(multiply(99, 0), 0)

    # ✅ DIVISION TESTS
    def test_TC009_divide_positive(self):
        self.assertEqual(divide(20, 4), 5)

    def test_TC010_divide_decimal(self):
        self.assertAlmostEqual(divide(10, 3), 3.333, places=3)

    # ❌ INVALID INPUT TESTS
    def test_TC014_divide_by_zero(self):
        self.assertEqual(divide(10, 0), "Error: Cannot divide by zero")

    def test_TC015_divide_negative(self):
        self.assertAlmostEqual(divide(-10, 2), -5)

    def test_TC016_multiply_decimal(self):
        self.assertAlmostEqual(multiply(1.5, 2.0), 3.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)