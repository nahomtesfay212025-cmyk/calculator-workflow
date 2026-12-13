import unittest
from calculator import addition, subtraction

class TestCalculator(unittest.TestCase):
    def test_adds_two_numbers(self):
        self.assertEqual(addition(2,3),5)

    def test_subtracts_two_numbers(self):
        self.assertEqual(subtraction(2,3),-1)
