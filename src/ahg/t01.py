"""AHG-01. Decode one tagged spectral-height function over the rationals.

recover(unit, read) takes coordinates of the unit and a callable. For a tuple x
of rational coordinates read(x) returns exp(2*n*g*H_star(x)), exactly. Here g
is encoded by the normalization and is decoded on 2*unit. Supply an integer
or rational, never a rounded float. For a provably nonrational value return
None (an erasure at a clipped node). The example uses this convention.

The theorem presupposes realizability. Checks below catch inconsistent data
but need not certify an arbitrary oracle outside the queries used.
"""
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import comb, factorial, isqrt
from typing import NamedTuple

from sympy import ImmutableMatrix, Matrix, Rational, S, eye, sympify, zeros


class Recovered(NamedTuple):
    """Rows of readings and left-multiplication matrices for the coordinate basis."""
    readings: ImmutableMatrix
    actions: tuple[ImmutableMatrix, ...]

    def multiply(self, x, y):
        """Return coordinates of the product of two rational column vectors."""
        n = self.readings.cols
        u, v = _column(x), _column(y)
        if len(u) != n or len(v) != n:
            raise ValueError("wrong vector dimension")
        return tuple(sum((t * M for t, M in zip(u, self.actions)), zeros(n)) * v)


def _q(value):
    if isinstance(value, (str, bytes, bool)):
        raise ValueError("exact rational required")
    value = sympify(value)
    if getattr(value, "is_Rational", False) is not True:
        raise ValueError("use exact rational values and mark known irrational samples None")
    return value


def _column(values):
    return Matrix([_q(v) for v in values])


def _interpolate(nodes):
    """Newton interpolation, coefficients in increasing order."""
    poly, basis = [], [S.One]
    for x, y in nodes:
        val = sum(a * x**i for i, a in enumerate(poly))
        delta = (y - val) / sum(a * x**i for i, a in enumerate(basis))
        poly.append(S.Zero)
        poly = [a + delta*b for a, b in zip(poly, basis)]
        basis = [a - x*b for a, b in zip([S.Zero]+basis, basis+[S.Zero])]
    return poly


def _power_traces(samples, D, top):
    """Recover unnormalized traces of orders 1..top, with <=D clipped nodes."""
    if len(samples) != 4*D + 1:
        raise ValueError("expected 4D+1 heights")
    y = [S.Zero if t is None else _q(t) for t in samples]
    # A 4D-th finite difference removes every polynomial of degree <4D.
    # The remaining moments have support on the corrupted nodes only.
    # If E is the set of actual errors, the Hankel system says that the
    # Vandermonde matrix on E times (weight*error*L(node)) vanishes.
    # Since len(E) <= D its columns are independent, so L vanishes at each
    # error. A nonzero L of degree <= D leaves >= 3D+1 correct samples.
    weights = [(-1)**j * comb(4*D, j) * v for j, v in enumerate(y)]
    moment = [sum(a * (2*j)**k for j, a in enumerate(weights)) for k in range(2*D)]
    hankel = Matrix(D, D+1, lambda i, j: moment[i+j])
    L = tuple(hankel.nullspace()[0])
    good = [(2*j, v) for j, v in enumerate(y)
            if sum(a * (2*j)**k for k, a in enumerate(L)) != 0]
    p = _interpolate(good[:2*D+1])
    matches = sum(1 for j, v in enumerate(y)
                  if sum(a*(2*j)**k for k, a in enumerate(p)) == v)
    if matches < 3*D + 1 or p[-1] <= 0:
        raise ValueError("heights do not fit a translated determinant")
    q = [a/p[-1] for a in reversed(p)]
    # q(u) = det(I+uT)^2. Check it really is a square.
    root = [S.One]
    for k in range(1, D+1):
        root.append((q[k] - sum(root[j] * root[k-j] for j in range(1, k)))/2)
    if any(sum(root[j]*root[k-j] for j in range(k-D, D+1)) != q[k]
           for k in range(D+1, 2*D+1)):
        raise ValueError("determinant fit is not a square")
    # [u^(r-1)] q'/q = 2*(-1)^(r-1)*Tr(T^r).
    q += [S.Zero] * top
    logder = [S.Zero]
    for r in range(1, top+1):
        logder.append(r*q[r] - sum(logder[j]*q[r-j] for j in range(1, r)))
    return tuple((-1)**(r-1)*v/2 for r, v in enumerate(logder))


def recover(unit, read):
    """Return an exact Recovered(readings, actions) from a realizable oracle."""
    e = tuple(_column(unit))
    n = len(e)
    if not any(e):
        raise ValueError("the unit must be nonzero")

    @lru_cache(None)
    def query(x):
        val = read(x)
        if val is None:
            return None
        out = _q(val)
        if out < 1:
            raise ValueError("exponentiated height must be at least one")
        return out

    # At 2e, each block contributes the integer 2**(n-1)*(2+i) before squaring.
    v = query(tuple(2*t for t in e))
    g = next((j for j in range(1, n+1)
              if v == (2**(j*(n-1)) * (factorial(j+2)//2))**2), None)
    if g is None:
        raise ValueError("invalid channel normalization at twice the unit")
    D, top = n*g, g+3
    inverse = Matrix([[i**s for i in range(1, g+1)] for s in range(1, g+1)]).inv()
    interpolate = Matrix([[t**j for j in range(top+1)] for t in range(top+1)]).inv()

    @lru_cache(None)
    def traces(x):
        return _power_traces(
            [query(tuple(v+2*j*b for v, b in zip(x, e))) for j in range(4*D+1)],
            D, top)

    @lru_cache(None)
    def moments(x):
        # Row k, column r gives [t^k] Tr(T_(tx)^r).
        coeff = interpolate * Matrix([traces(tuple(t*v for v in x)) for t in range(top+1)])
        a = [Matrix.ones(g, 1)]
        for k in (1, 2, 3):
            rhs = []
            for s in range(1, g+1):
                known = S.Zero
                for j in range(g):
                    lower = S.Zero
                    if k == 2:
                        lower = comb(s, 2)*a[1][j]**2
                    elif k == 3:
                        lower = s*(s-1)*a[1][j]*a[2][j] + comb(s, 3)*a[1][j]**3
                    known += (j+1)**s * lower/s
                rhs.append(coeff[k, k+s]/(k+s) - known)
            a.append(inverse * Matrix(rhs))
        return a

    def polar(indices):
        k = len(indices)
        out = zeros(g, 1)
        for bits in product((0, 1), repeat=k):
            point = [0] * n
            for i, bit in zip(indices, bits):
                point[i] += bit
            out += (-1)**(k-sum(bits)) * moments(tuple(point))[k]
        return out/factorial(k)

    data = {I: polar(I) for k in (1, 2, 3)
            for I in combinations_with_replacement(range(n), k)}
    lam = Matrix.hstack(*(data[i,] for i in range(n)))
    B = Matrix(n*g, n, lambda r, j: data[tuple(sorted((r//g, j)))][r % g])
    rows = list(B.T.rref()[1])
    if len(rows) < n:
        raise ValueError("joint separation failed")
    left = B[rows, :].inv()
    actions = []
    for i in range(n):
        T = Matrix(n*g, n, lambda r, j: data[tuple(sorted((r//g, i, j)))][r % g])
        M = left*T[rows, :]
        if B*M != T or M*Matrix(e) != eye(n)[:, i]:
            raise ValueError("inconsistent product or unit")
        actions.append(ImmutableMatrix(M))
    if lam.rank() != g or lam*Matrix(e) != Matrix.ones(g, 1) or any(
        M*N != N*M for M in actions for N in actions
    ):
        raise ValueError("inconsistent readings or multiplication")
    return Recovered(ImmutableMatrix(lam), tuple(actions))


def demo():
    """Recover Q[u,v]/(u,v)^2 with lambda_1=a+b and lambda_2=a+c."""
    def sample(x):
        # Only nonnegative integral coordinates are queried in this example.
        # Each block has one root a. The other two are a+(i+-sqrt(d))/2.
        a, b, c = map(int, x)
        ans = 1
        for i, s in enumerate((b, c), 1):
            d = i*i + 4*i*s
            center = 2*a+i
            if max(0, center-2)**2 < d < (center+2)**2:
                # The smaller root has modulus <1. The larger is >=1.
                h = isqrt(d)
                if h*h != d:
                    return None
                factor = (center+h)//2
            else:
                factor = abs(a*(a+i)-i*s)
            ans *= (max(1, a)*factor)**2
        return ans
    return recover((1, 0, 0), sample)
