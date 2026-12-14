import unittest
from calculator import addition, subtraction, multiplication, division

class TestCalculator(unittest.TestCase):
    def test_adds_two_numbers(self):
        self.assertEqual(addition(2,3),5)

    def test_subtracts_two_numbers(self):
        self.assertEqual(subtraction(2,3),-1)

    def test_multiplys_two_numbers(self):
        self.assertEqual(multiplication(2,3),6)



    def test_division_two_numbers(self):
        self.assertEqual(division(6,3),2)

    def test_divides_to_decimal(self):
        self.assertEqual(division(5, 2), 2.5)

    def test_divides_negative_number(self):
        self.assertEqual(division(-6, 3), -2)

    def test_zero_divided_by_number(self):
        self.assertEqual(division(0, 5), 0)

    def test_division_by_zero(self):
        with self.assertRaises(ValueError):
            division(6, 0)