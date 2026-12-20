"""Finite rational examples and failure cases for AHG-07."""
from fractions import Fraction
import unittest

from sympy import eye, symbols

from ahg.t07 import preservers, recover_form

u, v, w, q = (1, 0), (0, 1), (1, 1), (1, -1)
x, y = symbols("x0:2")


class MixedKernelTests(unittest.TestCase):
    def test_preservers(self):
        self.assertEqual(preservers([[u], [v], [w]]), (eye(2),))
        self.assertEqual(len(preservers([[u], [v]])), 2)
        self.assertEqual(len(preservers([[u, v], [(0, 0)]])), 4)
        self.assertEqual(len(preservers([[u, u]])), 3)

    def test_quadratic(self):
        f = recover_form(u, [(u, v), (w, q)], [(w, w)])
        self.assertEqual(f.as_expr(), x**2 + y**2)
        f = recover_form(w, [(u, u), (v, v)])
        self.assertEqual(f.as_expr(), x*y)
        f = recover_form((Fraction(1, 2), 0), [(u, v), (w, q)])
        self.assertEqual(f.as_expr(), 4*x**2 + 4*y**2)

    def test_cubic(self):
        rows = [(u, u, v), (u, v, v), (w, w, q)]
        self.assertEqual(recover_form(u, rows).as_expr(), x**3 + y**3)
        rows = [(u, u, u), (u, v, v), (v, v, v)]
        self.assertEqual(recover_form(w, rows).as_expr(), x**2*y)

    def test_inconsistent_data(self):
        for args in [(u, [(u, v)]), (u, [(u, u), (v, v)]),
                     (u, [(u, u), (u, v), (v, v)]),
                     (u, [(u, v), (w, q)], [(v, u)]),
                     (u, [(u, v), (v, v)]), ((1,), [((1,), (0,))]),
                     (u, [(u, v), (w, w, q)])]:
            with self.assertRaises(ValueError):
                recover_form(*args)
        for bad in ([], [[]], [[(1, 2.1)]], [[u], [(1, 2, 3)]]):
            with self.assertRaises(ValueError):
                preservers(bad)


if __name__ == "__main__":
    unittest.main()
