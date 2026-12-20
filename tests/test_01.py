import unittest
from math import prod

from sympy import Matrix, Rational, eye
from ahg.t01 import recover, demo, _power_traces


class TaggedTests(unittest.TestCase):
    def test_componentwise(self):
        # lambda_i is the i-th coordinate and e=(1,1,1).
        def read(x):
            return prod(max(1, abs(value + (i+1 if i == k else 0)))**2
                        for i in range(3) for k, value in enumerate(x))
        got = recover((1, 1, 1), read)
        self.assertEqual(got.readings, eye(3))
        self.assertEqual(got.multiply((1, -2, 5), (6, 3, 1)), (6, -6, 5))

    def test_nilpotents(self):
        got = demo()
        self.assertEqual(got.readings, Matrix([[1, 1, 0], [1, 0, 1]]))
        self.assertEqual(got.multiply((0, 1, 0), (0, 0, 1)), (0, 0, 0))
        self.assertEqual(got.multiply((1, 2, 3), (4, 5, 6)), (4, 13, 18))

    def test_scalar_rescaling(self):
        # Unit has coordinate 3 and the unique eigenvalue at x is x/3+1.
        def read(x):
            r = Rational(x[0], 3) + 1
            return max(abs(r.p), r.q)**2
        got = recover((3,), read)
        self.assertEqual(got.readings[0, 0], Rational(1, 3))
        self.assertEqual(got.multiply((4,), (2,)), (Rational(8, 3),))

    def test_shift_errors(self):
        # Each of the three roots forces a different clipped sample.
        roots = (Rational(-1, 2), Rational(-5, 2), Rational(-17, 2))
        y = [prod(max(2, abs(4*j+2*x))**2 for x in roots) for j in range(13)]
        for erase in (False, True):
            if erase:
                y[1] = None
            self.assertEqual(_power_traces(y, 3, 7)[1:],
                             tuple(sum(x**k for x in roots) for k in range(1, 8)))

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            recover((0,), lambda x: 1)
        with self.assertRaises(ValueError):
            recover((1,), lambda x: 9.0)
        with self.assertRaises(ValueError):
            recover((1,), lambda x: 9 if x == (2,) else None)
