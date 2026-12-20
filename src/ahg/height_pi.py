"""Exact series coefficients for six fixed examples from Pi-General, §§5, 10–11.

Python 3.10+, standard library only. The local distributions are provided
as input. This module does not infer them from arbitrary polynomials.
"""

from decimal import Context, Decimal, ROUND_HALF_EVEN
from fractions import Fraction
from math import comb

# case: (prime, Q, numerator of P(Qw), denominator of P(Qw), mean).
# Coefficients are listed in ascending powers of w.
CASES = {
    "X":      (2, 2, (0, 1), (1, -1), Fraction(2)),
    "XY":     (2, 4, (0, 1, 2), (1, -3, 2), Fraction(8, 3)),
    "cubic":  (2, 4, (0, 3), (1, -1), Fraction(4, 3)),  # X³ − XY² − Y³
    "X(X-1)": (3, 3, (0, 1, 3), (1, -1), Fraction(2)),
    "X^2+1":  (5, 5, (0, 3, 5), (1, -1), Fraction(3, 2)),
    "X(X-8)": (2, 2, (0, 1, 0, 0, -1, 2), (1, -1), Fraction(17, 8)),
}


def _integer(x, name, minimum):
    if type(x) is not int or x < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}")


def _product(short, poly, n):
    """Multiply modulo t^(n+1)."""
    result = [0] * (n + 1)
    for j, a in enumerate(short):
        if a:
            for i in range(min(len(poly), n + 1 - j)):
                result[i + j] += a * poly[i]
    return result


def coefficients(case: str, n: int) -> tuple[int, ...]:
    """Return C_0 through C_n inclusive. See CASES for the accepted names."""
    _integer(n, "n", 0)
    if case not in CASES:
        raise ValueError(f"unknown case {case!r}, choose from {tuple(CASES)}")
    _, _, num, den, _ = CASES[case]
    # A(t)/B(t) = P(32Qt)/32. A(0)=0, B(0)=1 in all six examples.
    a = [0] + [x * 32**(j - 1) for j, x in enumerate(num) if j]
    b = [x * 32**j for j, x in enumerate(den)]
    h = [comb(2 * j, j)**2 for j in range(n + 1)]
    h2 = _product(h, h, n)

    # Homogeneous Horner evaluation of H(A/B)^2 through order n.
    # At each step U/V becomes h2[k] + (A/B)(U/V).
    u, v = [h2[n]], [1]
    for weight in reversed(h2[:-1]):
        v = _product(b, v, n)
        u = [x + weight * y for x, y in zip(_product(a, u, n), v)]

    # Power series division, using V(0)=1.
    c = []
    for j in range(n + 1):
        c.append(u[j] - sum(v[i] * c[j - i] for i in range(1, j + 1)))
    return tuple(c)


def pi_estimate(case: str, n: int = 80, digits: int = 24) -> Decimal:
    """Return pi_N rounded to 'digits' significant figures.

    Only n controls the series truncation. The requested display precision
    does not guarantee that many correct digits of pi.
    """
    _integer(n, "n", 1)
    _integer(digits, "digits", 1)
    c = coefficients(case, n)
    _, q, _, _, mu = CASES[case]
    beta = 32 * q
    total = 0
    for j in range(1, n + 1):
        total = beta * total + j * c[j]
    # Keep all arithmetic exact until a single final decimal division.
    ctx = Context(prec=digits, rounding=ROUND_HALF_EVEN)
    return ctx.divide(Decimal(2 * mu.numerator * beta**n),
                      Decimal(mu.denominator * total))
