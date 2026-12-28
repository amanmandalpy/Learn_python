import unittest

from calculator import add, subtract, multiply, divide


class CalculatorTests(unittest.TestCase):

    def test_add(self):
        result = add(2,5)
        self.assertEqual(result, 7)

    def test_subtract(self):
            result = subtract(5,2)
            self.assertEqual(result, 3)


    def test_multiply(self):
            result = multiply(2,5)
            self.assertEqual(result, 10)

    def test_divide(self):
            result = divide(6,2)
            self.assertEqual(result, 3)      

if __name__ == "__main__":
      unittest.main()          