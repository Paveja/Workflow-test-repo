import unittest

from app.calc import add, multiply, is_even, average


class CalcTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_multiply(self):
        self.assertEqual(multiply(4, 5), 20)

    def test_is_even(self):
        self.assertTrue(is_even(4))
        self.assertFalse(is_even(7))

    def test_average(self):
        self.assertEqual(average([2, 4, 6]), 4)

    def test_average_of_empty_list_is_zero(self):
        # Fails until the bug in app/calc.py is fixed.
        self.assertEqual(average([]), 0)


if __name__ == "__main__":
    unittest.main()
