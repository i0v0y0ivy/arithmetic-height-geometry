"""AHG-02. Divisibility thresholds for nonconstant homogeneous integer forms.

Pass a SymPy polynomial expression in commutative symbols or a SymPy Poly.
No factorization over algebraic extensions or numerical evaluation is needed.
The optional packing computation is exponential and intended for small grids.
"""

from itertools import product
from math import inf
from operator import index

from sympy import Poly, Symbol, ZZ, default_sort_key, isprime
from sympy.core.expr import Expr
from sympy.polys.matrices import DomainMatrix
from sympy.polys.polyerrors import PolynomialError

__all__ = ["threshold", "log_rank", "packing"]


def _integer(value, minimum):
    try:
        n = index(value)
    except TypeError as exc:
        raise ValueError(f"expected an integer >= {minimum}") from exc
    if isinstance(value, bool) or n < minimum:
        raise ValueError(f"expected an integer >= {minimum}")
    return n


def _form(F):
    if isinstance(F, Poly):
        F = F.as_expr()
    if not isinstance(F, Expr) or not F.free_symbols:
        raise ValueError("expected a nonconstant SymPy polynomial")
    xs = sorted(F.free_symbols, key=default_sort_key)
    if not all(isinstance(x, Symbol) and x.is_commutative for x in xs):
        raise ValueError("use commutative SymPy symbols")
    try:
        f = Poly(F, *xs)
    except PolynomialError as exc:
        raise ValueError("expected a polynomial") from exc
    if (f.is_zero or f.total_degree() < 1 or not f.is_homogeneous
            or not all(c.is_Integer is True for c in f.coeffs())):
        raise ValueError("expected a positive-degree homogeneous integral form")
    return f.set_domain(ZZ)


def _rank(f, j):
    # A_alpha = f**k * partial**alpha log(f), with |alpha|=k.
    # Sorted differentiation indices enumerate each multi-index exactly once.
    df = [f.diff(x) for x in f.gens]
    rows = [(i, g) for i, g in enumerate(df) if g]
    for k in range(1, j):
        nxt = []
        for last, a in rows:
            for i in range(last, len(df)):
                b = f * a.diff(f.gens[i]) - k * a * df[i]
                if b:
                    nxt.append((i, b))
        rows = nxt
    columns, matrix = {}, {}
    for r, (_, a) in enumerate(rows):
        matrix[r] = {columns.setdefault(e, len(columns)): ZZ(c)
                     for e, c in a.terms()}
    return DomainMatrix(matrix, (len(rows), len(columns)), ZZ).to_field().rank()


def log_rank(F, j):
    """Dimension over Q of the span of the order-j log derivatives, j>=1."""
    return _rank(_form(F), _integer(j, 1))


def threshold(F):
    """Return the exact minimum b as an int, or math.inf if no such b exists."""
    f = _form(F)
    m = int(f.total_degree())
    s = max(2, m - _rank(f, 1) + 1)
    r = _rank(f, s)
    return r if r <= m else inf


def _clique_size(neighbors):
    # A greedy coloring is an upper bound for cliques in each ordered prefix.
    best = 0
    stack = [(0, (1 << len(neighbors)) - 1)]
    while stack:
        chosen, pool = stack.pop()
        best = max(chosen, best)
        if chosen + pool.bit_count() <= best:
            continue
        ordered = []
        remaining = pool
        color = 0
        while remaining:
            color += 1
            available = remaining
            while available:
                bit = available & -available
                v = bit.bit_length() - 1
                ordered.append((bit, v, color))
                remaining ^= bit
                available &= remaining & ~neighbors[v]
        children = []
        for bit, v, upper in reversed(ordered):
            if chosen + upper <= best:
                break
            pool ^= bit
            nxt = pool & neighbors[v]
            if nxt:
                children.append((chosen + 1, nxt))
            else:
                best = max(chosen + 1, best)
        stack.extend(reversed(children))
    return best


def packing(F, p):
    """Exact alpha_p, including the singleton if every difference is a zero.

    Enumerates the full finite grid in active variables and solves a maximum
    clique problem. Omitted variables cannot change the packing number.
    """
    f, p = _form(F), _integer(p, 2)
    if not isprime(p):
        raise ValueError("p must be prime")
    # Trial division certifies the modulus even beyond deterministic isprime.
    if p >= 2**64:
        from math import isqrt
        if any(p % i == 0 for i in range(2, isqrt(p) + 1)):
            raise ValueError("p must be prime")
    terms = [(e, int(c) % p) for e, c in f.terms() if int(c) % p]
    if not terms:
        return 1

    def zero(x):
        value = 0
        for powers, coefficient in terms:
            for xi, exponent in zip(x, powers):
                if exponent:
                    coefficient = coefficient * pow(xi, exponent, p) % p
            value += coefficient
        return value % p == 0

    zeros = {x for x in product(range(p), repeat=len(f.gens)) if zero(x)}
    if len(zeros) == p ** len(f.gens):
        return 1
    # The origin is isolated. Keep it implicitly for the singleton case.
    points = sorted(x for x in zeros if any(x))
    neighbors = [0] * len(points)
    for i, x in enumerate(points):
        for j in range(i):
            if tuple((u - v) % p for u, v in zip(x, points[j])) not in zeros:
                neighbors[i] |= 1 << j
                neighbors[j] |= 1 << i
    return max(1, _clique_size(neighbors))
