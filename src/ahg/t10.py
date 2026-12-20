"""AHG 10. Finite Fourier check for split orders with congruent coordinates.

O = Z_p^d, R = Z_p*1 + p^k O, k >= 1, d >= 2. The trace pairing is
the dot product. Lists of coefficients start with the constant term.
All calculations are exact. No analytic continuation is performed.
"""
from itertools import product
from math import prod
from sympy import Symbol, cancel, Poly, isprime


def split_order(p: int, d: int, k: int = 1, *, max_rows=50000):
    """Compute both correction polynomials independently by finite sums."""
    if any(type(z) is not int for z in (p, d, k, max_rows)):
        raise TypeError("all arguments must be integers")
    if not isprime(p) or d < 2 or k < 1 or max_rows < 1:
        raise ValueError("prime p, d >= 2, k >= 1 and positive max_rows required")
    if k*(d-1) > max_rows.bit_length() or p**(k*(d-1)) > max_rows:
        raise OverflowError("too many classes for this budget")
    m = p**k
    c, delta = k*d, k*(d-1)
    t = Symbol('t')
    # Branch factor for a residue modulo m, normalized by unit volume one.
    def branch(x):
        if x == 0:
            return t**k
        j = 0
        while x % p == 0:
            x //= p
            j += 1
        return (1-t)*t**j / ((p-1)*p**(k-j-1))
    table = [branch(i) for i in range(m)]
    # A consists of constant tuples. Its annihilator has coordinate sum zero.
    diagonal = sum(g**d for g in table)
    perpendicular = sum(prod(table[x] for x in row)*table[-sum(row) % m]
                        for row in product(range(m), repeat=d-1))
    u = ((p-1)*p**(k-1))**(d-1)
    R = Poly(cancel(u*diagonal), t, domain='ZZ')
    dual = Poly(cancel(u*t**(2*delta-c)*perpendicular), t, domain='ZZ')
    difference = R.as_expr() - p**delta*t**(2*delta)*dual.as_expr().subs(t,1/(p*t))
    def coeffs(poly):
        return tuple(int(z) for z in reversed(poly.all_coeffs()))
    return dict(delta=delta, conductor_length=c, G=2*delta-c,
                R=coeffs(R), dual=coeffs(dual),
                paired=cancel(difference)==0, self_reflecting=R==dual)

