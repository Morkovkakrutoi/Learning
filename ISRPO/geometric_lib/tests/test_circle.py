import unittest
import math
from circle import area, perimeter

class CircleTestCase(unittest.TestCase):
    def test_area_zero(self):
        res = area(10)
        self.assertEqual(res, math.pi * 100)

    def test_pi_value(self):
        res = area(3)
        self.assertEqual(res, math.pi * 9)

    def test_perimeter(self):
        res = perimeter(3)
        self.assertEqual(res, 2 * math.pi * 3)