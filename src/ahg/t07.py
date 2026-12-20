"""AHG-07. Finite rational witnesses for the contraction-kernel theorem.

The input vector space is the effective quotient with a rational basis.
The module does not enumerate all maps on an unspecified abelian group.
"""

from itertools import combinations_with_replacement
from math import factorial, prod
from numbers import Rational as RationalNumber

from sympy import ImmutableMatrix, Matrix, Poly, QQ, Rational, symbols, zeros

__all__ = ["preservers", "recover_form"]


def _vector(entries, n=None):
    v = tuple(entries)
    if not v or (n is not None and len(v) != n):
        raise ValueError("incompatible vector dimensions")
    if not all(isinstance(x, RationalNumber) and not isinstance(x, bool)
               for x in v):
        raise ValueError("use exact rational coordinates")
    return tuple(Rational(x.numerator, x.denominator) for x in v)


def preservers(kernels):
    """Basis over Q of all matrices sending each listed subspace into itself.

    A subspace is specified by a list of spanning vectors, each a tuple.
    Represent a zero subspace by a list containing a zero vector.
    Matrices act on columns. A full kernel basis may be obtained separately
    from zero witnesses, with a witness of nonvanishing to exclude all V.
    """
    rows, n = [], None
    for block in kernels:
        vectors = []
        for v in block:
            v = _vector(v, n)
            n = len(v)
            vectors.append(v)
        if not vectors:
            raise ValueError("use a zero vector for the zero subspace")
        # Every normal a to the span and every generator v give a^T T v=0.
        for a in Matrix(vectors).nullspace():
            for v in vectors:
                rows.append([b * x for b in a for x in v])
    if n is None:
        raise ValueError("supply at least one subspace")
    equations = Matrix(rows) if rows else zeros(0, n*n)
    return tuple(ImmutableMatrix(n, n, list(c))
                 for c in equations.nullspace())


def recover_form(e, zero, nonzero=()):
    """Recover the normalized Poly in x0,...,x{n-1} from d-tuple witnesses.

    Each row of zero or nonzero contains d vectors, where d >= 2.
    The zero products must span a hyperplane in Sym^d(Q^n). Reject
    underdetermined, inconsistent, unnormalizable and ineffective inputs.
    Validation concerns only the supplied witnesses.
    """
    e = _vector(e)
    n = len(e)
    if n < 2:
        raise ValueError("effective dimension must be at least two")
    zero = [tuple(w) for w in zero]
    if not zero or len(zero[0]) < 2:
        raise ValueError("need zero witnesses with degree >= 2")
    d = len(zero[0])
    # Coordinates in the monomial basis of the symmetric algebra.
    basis = [tuple(t.count(i) for i in range(n))
             for t in combinations_with_replacement(range(n), d)]
    origin = (0,) * n

    def product_row(witness):
        vectors = tuple(_vector(v, n) for v in witness)
        if len(vectors) != d:
            raise ValueError("witness degree mismatch")
        coordinates = {origin: Rational(1)}
        for v in vectors:
            nxt = {}
            for mon, coefficient in coordinates.items():
                for i, xi in enumerate(v):
                    if xi:
                        new = mon[:i] + (mon[i] + 1,) + mon[i+1:]
                        nxt[new] = nxt.get(new, 0) + coefficient * xi
            coordinates = nxt
        return [coordinates.get(mon, 0) for mon in basis]

    candidates = Matrix([product_row(w) for w in zero]).nullspace()
    if len(candidates) != 1:
        raise ValueError("zero products must span exactly a hyperplane")
    b = candidates[0]
    norm = b.dot(product_row((e,) * d))
    if norm == 0:
        raise ValueError("the anchor power belongs to the zero span")
    if any(b.dot(product_row(w)) == 0 for w in nonzero):
        raise ValueError("a nonzero witness belongs to the zero span")
    # The diagonal of a symmetric d-form has multinomial coefficients.
    terms = {mon: value * factorial(d) / prod(factorial(k) for k in mon) / norm
             for mon, value in zip(basis, b) if value}
    xs = symbols(f"x0:{n}")
    polynomial = Poly.from_dict(terms, *xs, domain=QQ)
    # The radical is the space of linear relations among first derivatives.
    derivatives = [polynomial.diff(x).as_dict() for x in xs]
    indices = set().union(*(a.keys() for a in derivatives))
    if Matrix([[a.get(i, 0) for i in indices] for a in derivatives]).rank() < n:
        raise ValueError("common radical is nonzero, pass to the quotient first")
    return polynomial
