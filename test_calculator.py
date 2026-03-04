import unittest
import calculator


class TestCalculator(unittest.TestCase):
    def test_addition(self):
        assert calculator.calculation(["2", "3"], "+") == 5

    def test_subtraction(self):
        assert calculator.calculation(["5", "2"], "-") == 3

    def test_multiplication(self):
        assert calculator.calculation(["4", "3"], "*") == 12

    def test_division(self):
        assert calculator.calculation(["10", "2"], "/") == 5
    
    def test_exponentiation(self):
        assert calculator.calculation(["2", "3"], "^") == 8

    def test_division_by_zero(self):
        assert calculator.calculation(["10", "0"], "/") == "Error: Can't divide by zero"

    def test_invalid_input(self):
        assert calculator.calculation(["10", "2"], "%") == "Error: Invalid operation"

    def test_non_numeric_input(self):
        assert calculator.calculation(["a", "b"], "+") == "Error: Invalid input."


if __name__ == "__main__":
    unittest.main()