import unittest
from square import area, perimeter

class CircleTestCase(unittest.TestCase):
    def test_area_zero(self):
        res = area(0)
        self.assertEqual(res, 0)

    def test_basic_area(self):
        res = area(2)
        self.assertEqual(res, 4)

    def test_perimeter(self):
        res = perimeter(25)
        self.assertEqual(res, 100)