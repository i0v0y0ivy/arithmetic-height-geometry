import unittest

import sympy as sp
from ahg.t04 import split4, split4_from_jet

x, y, z = sp.symbols("x y z")


class SinglePointTests(unittest.TestCase):
    def test_factors_versus_blocks(self):
        a = split4(x*y*(x+y), (x, y), (1, 1))
        self.assertEqual(a.blocks, 1)
        self.assertEqual(a.D, sp.Matrix([[1, -1], [-1, 1]])/4)
        self.assertEqual(a.projectors(), (sp.eye(2),))
        b = split4(x*y, (x, y), (1, 1))
        self.assertEqual(b.blocks, 2)

    def test_totally_real_algebra(self):
        r = split4(x**2 - 2*y**2, (x, y), (1, 0))
        a = r.operator([0, 1])
        self.assertEqual(a*a, 2*sp.eye(2))
        p, q = r.projectors()
        self.assertEqual(p+q, sp.eye(2))
        self.assertEqual(p*q, sp.zeros(2))
        self.assertEqual(p*p, p)
        self.assertEqual(q*q, q)

    def test_fourth_order_needed(self):
        H = x**2*y**2
        a = split4(H, (x, y), (1, 1))
        b = split4(H-sp.Rational(36, 625)*(x-y)**4, (x, y), (1, 1))
        self.assertEqual(a.B, b.B)
        self.assertEqual(a.L, b.L)
        self.assertEqual(a.blocks, 2)
        self.assertEqual(b.D, sp.Matrix([[1, -1], [-1, 1]])*sp.Rational(432, 625))

    def test_jet_and_polynomial_agree(self):
        symbols = (x, y, z)
        H = (x+y)*(x-y)*(x+2*z)**3
        e = (1, 0, 0)
        def derivative(I):
            self.assertLessEqual(len(I), 4)
            v = H.diff(*(symbols[i] for i in I)) if I else H
            return v.subs(dict(zip(symbols, e)))
        r = split4_from_jet(e, derivative)
        self.assertEqual(r, split4(H, symbols, e))
        self.assertEqual(r.blocks, 3)
        ps = r.projectors()
        self.assertEqual(sum(ps, sp.zeros(3)), sp.eye(3))
        for p in ps:
            self.assertEqual(p*p, p)
            self.assertEqual(p.rank(), 1)

    def test_hyperbolicity_is_external(self):
        H = (x**2-y**2)**3
        # These inputs have identical 4-jets. The second fails hyperbolicity.
        self.assertEqual(split4(H, (x, y), (1, 0)),
                         split4(H+y**6, (x, y), (1, 0)))
        for bad in (x**2+y**2, x**2, x*y+x):
            with self.assertRaises(ValueError):
                split4(bad, (x, y), (1, 1))
        with self.assertRaises(ValueError):
            split4(x*y, (x, y), (1, 0))
        with self.assertRaises(ValueError):
            split4(x*y, (x, y), (1, 1.0))


if __name__ == "__main__":
    unittest.main()
