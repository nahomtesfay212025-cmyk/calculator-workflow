import unittest
from calculator import addition

class TestAddition(unittest.TestCase):
    def test_adds_two_numbers(self):
        self.assertEqual(addition(2,3),5)