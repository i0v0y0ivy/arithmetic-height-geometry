"""AHG-02 regression tests. Run with python3 -m unittest discover -s tests."""
import itertools
import math
import unittest

import sympy as sp

from ahg.t02 import log_rank, packing, threshold

x, y, z = sp.symbols("x y z")


class ThresholdTests(unittest.TestCase):
    def test_split(self):
        self.assertEqual(threshold(x), 1)
        self.assertEqual(threshold(-6 * (x - y) ** 5), 1)
        self.assertEqual(threshold(sp.Poly(x ** 2 + y ** 2, x, y)), 2)
        f = x * y * (x + y) * (x - y)
        self.assertEqual([log_rank(f, k) for k in range(1, 5)], [2, 3, 4, 4])
        self.assertEqual(threshold(f), 4)
        self.assertEqual(threshold(x ** 2 * y * (x + y)), 3)

    def test_nonlinear(self):
        f = x * z - y ** 2
        self.assertEqual(threshold(f), math.inf)
        self.assertEqual(threshold(f * x ** 2), math.inf)
        self.assertEqual(log_rank(f, 2), 6)
        self.assertEqual(threshold(x ** 2 + y ** 2 + z ** 2), math.inf)

    def test_small_grid(self):
        self.assertEqual(packing(x * y * (x + y), 2), 1)
        self.assertEqual(packing(x * y * (x + y), 5), 3)
        self.assertEqual(packing(5*x*y, 5), 1)
        self.assertEqual(packing(x**2 + y**2, 3), 1)
        self.assertEqual(packing(x**2 + y**2, 5), 2)
        self.assertEqual(packing(x*z - y**2, 3), 4)

    def test_exhaustive_comparison(self):
        # Independent enumeration of all subsets on grids of size <=9.
        for f in (x**2 + y**2, x*y, x*y*(x+y), x**2-y**2):
            evaluate = sp.lambdify((x, y), f, "math")
            for p in (2, 3):
                points = [v for v in itertools.product(range(p), repeat=2)
                          if evaluate(*v) % p == 0]
                brute = max(k for k in range(1, len(points)+1)
                            if any(all(evaluate(a-c, b-d) % p
                                       for (a,b),(c,d) in itertools.combinations(sub, 2))
                                   for sub in itertools.combinations(points, k)))
                self.assertEqual(packing(f, p), brute)

    def test_errors(self):
        for f in (0, x + 1, sp.sin(x), x / 2, x ** -1, x**2 + 1.0*y**2):
            with self.assertRaises(ValueError):
                threshold(f)
        with self.assertRaises(ValueError):
            packing(x, 4)
        for j in (0, True, 1.1):
            with self.assertRaises(ValueError):
                log_rank(x, j)


if __name__ == "__main__":
    unittest.main()
