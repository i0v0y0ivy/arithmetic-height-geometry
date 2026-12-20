import unittest
from math import comb
import sympy as sp
from ahg.t03 import boundary, cubic, recover, second_rank


class SquareHeight(unittest.TestCase):
    def test_cubic(self):
        points = []
        def sample(v):
            points.append(v)
            return cubic(v)
        a = recover(3, sample)
        self.assertEqual(a["samples"], 28)
        self.assertEqual(len(set(points)), comb(8, 2))
        self.assertEqual(a["rank"], 3)
        self.assertEqual(sp.expand(a["form"] - cubic(a["variables"])), 0)
        self.assertEqual(a["left"][1]**3, 2*sp.eye(3))
        self.assertEqual(a["left"][1]**2, a["left"][2])
        self.assertTrue(sp.Poly(a["primitive_polynomial"]).is_irreducible)

    def test_boundary(self):
        b = recover(3, boundary)
        self.assertEqual(b["rank"], 6)
        self.assertIsNone(b["left"])

    def test_small_dimensions(self):
        self.assertEqual(recover(1, lambda v: v[0]**2)["rank"], 1)
        a = recover(2, lambda v: (v[0]**2 + v[1]**2)**2)
        self.assertEqual(a["left"][1]**2, -sp.eye(2))

    def test_missing_hypotheses(self):
        x,y = sp.symbols("x y")
        self.assertEqual(second_rank(x**4+y**4, (x,y)), 3)
        with self.assertRaises(ValueError):
            recover(2, lambda v: v[0]**4 + v[1]**4)
        with self.assertRaises(ValueError):
            recover(2, lambda v: (v[0]**2 - v[1]**2)**2)
        with self.assertRaises(ValueError):
            recover(2, lambda v: v[0]**4)
