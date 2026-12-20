import unittest
from decimal import Decimal, getcontext
from math import comb
import ahg
from ahg import height_pi


def by_counts(case, n):
    """Compute the small-order coefficients independently from active counts."""
    q = height_pi.CASES[case][1]
    counts = [1]
    for k in range(1, n+1):
        if case == "XY":
            counts.append(2**(k+1)-1)
        elif case in ("X(X-1)", "X^2+1") or case == "X(X-8)" and k >= 4:
            counts.append(2)
        else:
            counts.append(1)
    def multiply(x, y):
        return [sum(x[i]*y[j-i] for i in range(j+1)) for j in range(n+1)]
    b = [0]+[(q*counts[k-1]-counts[k])*32**(k-1) for k in range(1,n+1)]
    power = [1]+[0]*n
    h = power.copy()
    for k in range(1,n+1):
        power = multiply(power, b)
        h = [c+comb(2*k,k)**2*p for c,p in zip(h,power)]
    return tuple(multiply(h,h))


class PiTests(unittest.TestCase):
    def test_exact_coefficients(self):
        self.assertEqual(len(height_pi.CASES), 6)
        for case in height_pi.CASES:
            self.assertEqual(ahg.coefficients(case,16), by_counts(case,16))
        self.assertEqual(ahg.coefficients("cubic",5), (1,24,1560,104640,7197528,505068864))

    def test_approximations(self):
        precision = getcontext().prec
        pi = Decimal("3.141592653589793238462643383279502884197169399375105820974944592")
        self.assertEqual(ahg.pi_estimate("cubic",70), Decimal("3.14159265358983859857842"))
        for case in height_pi.CASES:
            error = ahg.pi_estimate(case,270,digits=64) - pi
            self.assertTrue(Decimal(0)<error<Decimal("1e-24"))
        self.assertEqual(getcontext().prec,precision)

    def test_invalid(self):
        for case,n in [("unknown",2), ("X",0), ("XY",1.3), ("X",True)]:
            with self.assertRaises(ValueError):
                ahg.pi_estimate(case,n)
        with self.assertRaises(ValueError):
            ahg.pi_estimate("X",1,digits=0)
