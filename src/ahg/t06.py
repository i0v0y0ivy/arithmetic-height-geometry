"""AHG 06. Distinct sums and the height of commuting rational matrices.

The matrices act on column vectors in the chosen full lattice basis. For an
algebra use the multiplication matrices. All inputs must be exact. E.g.
>>> ops = [[["3/2"]]]
>>> denominator(ops), layer_index(ops, 2), triangular_height_power(ops)
(2, 2, 3)

For the counting experiment, sums are counted only once, even if several
words or signed coefficient arrays give the same output. Enumeration is for
small cases and raises OverflowError rather than returning partial counts.
"""
from math import lcm

from sympy import Matrix, Poly, QQ, eye, symbols, zeros
from sympy.matrices.normalforms import hermite_normal_form


def _nat(value, name, positive=False):
    if type(value) is not int or value < int(positive):
        raise ValueError(f"{name} must be a {'positive' if positive else 'nonnegative'} integer")
    return value


def _operators(matrices):
    ops = tuple(Matrix(a) for a in matrices)
    if not ops or ops[0].rows < 1:
        raise ValueError("provide at least one positive-dimensional matrix")
    n = ops[0].rows
    for i, a in enumerate(ops):
        if a.shape != (n, n) or any(x.is_Rational is not True for x in a):
            raise ValueError("use square matrices of the same size over the rationals")
        if any(a*b != b*a for b in ops[:i]):
            raise ValueError("the operators must commute")
    return ops


def denominator(matrices):
    """Least common denominator D of the coefficient list of det(sum X_i A_i)."""
    ops = _operators(matrices)
    n = ops[0].rows
    xs = symbols(f"x0:{len(ops)+1}")
    pencil = sum((x*a for x, a in zip(xs, (eye(n), *ops))), zeros(n))
    poly = Poly(pencil.det(method="berkowitz"), *xs, domain=QQ)
    return lcm(*(int(x.q) for x in poly.coeffs()))


def triangular_height_power(matrices):
    """Return exp(n*h) exactly when all matrices are upper or all lower triangular."""
    ops = _operators(matrices)
    if not (all(a.is_upper for a in ops) or all(a.is_lower for a in ops)):
        raise ValueError("a common triangular basis is required for this function")
    power = denominator(ops)
    for i in range(ops[0].rows):
        power *= max([1] + [abs(a[i, i]) for a in ops])
    return int(power)  # A product of integral projective sup norms over Q.


def _columns(ops, q):
    """Generate all distinct vectors A^alpha e_j of degree at most q."""
    n = ops[0].rows
    front = {tuple(col) for col in eye(n).columnspace()}
    seen = front.copy()
    for _ in range(q):
        front = {tuple(a * Matrix(v)) for a in ops for v in front} - seen
        if not front:
            break
        seen.update(front)
    d = lcm(*(int(x.q) for col in seen for x in col))
    return d, {tuple(int(x*d) for x in col) for col in seen}


def layer_index(matrices, q):
    """Exact [M_q : M_(q-1)] for q>=1 via integral column Hermite form."""
    ops = _operators(matrices)
    _nat(q, "q", True)
    n = ops[0].rows

    def index_over_start(j):
        d, cols = _columns(ops, j)
        determinant = abs(int(hermite_normal_form(Matrix(sorted(cols)).T).det()))
        return d**n // determinant

    return index_over_start(q) // index_over_start(q-1)


def count_sums(matrices, q, budget=None, *, max_states=200_000):
    """Exact N_q. The default repetition budget is (q+1)**(s+1).

    Shortest-path search adjoins one signed column at a time. A cap on
    distinct states bounds the number of points stored, not total runtime.
    """
    ops = _operators(matrices)
    _nat(q, "q")
    _nat(max_states, "max_states", True)
    if budget is None:
        budget = (q+1)**(len(ops)+1)
    _nat(budget, "budget")
    if budget == 0:
        return 1
    _, moves = _columns(ops, q)
    origin = (0,)*ops[0].rows
    moves.discard(origin)
    moves |= {tuple(-x for x in v) for v in moves}
    front = {origin}
    seen = front.copy()
    for _ in range(budget):
        nxt = set()
        for x in front:
            for y in moves:
                z = tuple(a+b for a, b in zip(x, y))
                if z not in seen:
                    if len(seen) >= max_states:
                        raise OverflowError("too many distinct sums, reduce q or budget")
                    seen.add(z)
                    nxt.add(z)
        front = nxt
        if not front:
            break
    return len(seen)
