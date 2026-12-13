import unittest
from main import select

class Test(unittest.TestCase):
    def test_filter(self):
        rows = [{"LocalPort": 80}, {"LocalPort": 8080}]
        self.assertEqual(select(rows, 80), rows[:1])
        self.assertEqual(select(rows, None), rows)
