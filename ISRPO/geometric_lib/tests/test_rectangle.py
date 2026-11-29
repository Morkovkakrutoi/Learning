import unittest
from rectangle import area, perimeter

class RectangleTestCase(unittest.TestCase):
    def test_zero_mul(self):
       res = area(10, 0)
       self.assertEqual(res, 0)
       
    def test_square_mul(self):
       res = area(10, 10)
       self.assertEqual(res, 100)

    def test_wrong_parameteres(self):
       res = area(-1, 67)
       self.assertEqual(res, -67)

    def test_peimeter_basic(self):
       res = perimeter(13, 18)
       self.assertEqual(res, 62)

    def test_perimeter(self):
       res = perimeter(-1, 67)
       self.assertEqual(res, 132)
