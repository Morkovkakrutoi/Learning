import unittest
from triangle import area, perimeter

class RectangleTestCase(unittest.TestCase):
    def test_zero_mul(self):
       res = area(100000000, 0)
       self.assertEqual(res, 0)
       
    def test_odd_multiple(self):
       res = area(5, 7)
       self.assertEqual(res, 17.5)

    def test_wrong_parameteres(self):
       res = perimeter(-1, 67, 1)
       self.assertEqual(res, 67)

