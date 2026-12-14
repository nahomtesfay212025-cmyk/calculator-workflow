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