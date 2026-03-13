import unittest
from calculator import Calculator


class TestCalculator(unittest.TestCase):



    def test_addition(self):
        assert Calculator.calculate("2+3") == 5
        assert Calculator.calculate("2 + 3") == 5
        assert Calculator.calculate("-2+3") == 1
        assert Calculator.calculate("2+-3") == -1
        assert Calculator.calculate("-2+-3") == -5

    def test_subtraction(self):
        assert Calculator.calculate("5-2") == 3
        assert Calculator.calculate("5 - 2") == 3
        assert Calculator.calculate("-5-2") == -7
        assert Calculator.calculate("5--2") == 7
        assert Calculator.calculate("-5--2") == -3

    def test_multiplication(self):
        assert Calculator.calculate("4*3") == 12
        assert Calculator.calculate("4 * 3") == 12
        assert Calculator.calculate("-4*3") == -12
        assert Calculator.calculate("4*-3") == -12
        assert Calculator.calculate("-4*-3") == 12

    def test_division(self):
        assert Calculator.calculate("10/2") == 5
        assert Calculator.calculate("10 / 2") == 5
        assert Calculator.calculate("-10/2") == -5
        assert Calculator.calculate("10/-2") == -5
        assert Calculator.calculate("-10/-2") == 5

    def test_exponentiation(self):
        assert Calculator.calculate("2^3") == 8

    def test_division_by_zero(self):
        assert Calculator.calculate("10/0") == "Error: Can't divide by zero"

    def test_invalid_input(self):
        assert Calculator.calculate("10%2") == "Error: Invalid operation"

    def test_non_numeric_input(self):
        assert Calculator.calculate("a+b") == "Error: Invalid input."


if __name__ == "__main__":
    unittest.main()