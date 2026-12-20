"""AHG 04. One-point splitting of real hyperbolic forms.

Use exact rational coefficients and rational base points. Hyperbolicity is a
mathematical hypothesis; it is not certified by this code. A spurious split
can occur for a nonhyperbolic input even if all the sanity checks pass.
"""
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations

import sympy as sp


def _rational(x):
    if isinstance(x, (str, bytes, float, bool)):
        raise ValueError("use exact rationals")
    y = sp.sympify(x)
    if not isinstance(y, sp.Rational):
        raise ValueError("use exact rationals")
    return y


@dataclass(frozen=True)
class Splitting:
    """B, fourth-order defect D, coordinate matrices L, basis of ker D."""
    B: sp.ImmutableMatrix
    D: sp.ImmutableMatrix
    L: tuple
    kernel: tuple

    @property
    def blocks(self):
        """Number of independent real blocks under the theorem's hypotheses."""
        return len(self.kernel)

    def operator(self, u):
        """Return L_u. Its action on the kernel is multiplication for u in ker D."""
        u = tuple(_rational(x) for x in u)
        if len(u) != self.B.rows:
            raise ValueError("wrong dimension")
        return sum((x * A for x, A in zip(u, self.L)), sp.zeros(self.B.rows))

    def separator(self):
        """Find a rational u with as many distinct eigenvalues as real blocks."""
        b = self.blocks
        # c_i(u(t))-c_j(u(t)) is nonzero of degree <= b-1 for each pair.
        forbidden = (b - 1) * b * (b - 1) // 2
        for t in range(forbidden + 1):
            u = sum((t**j * v for j, v in enumerate(self.kernel)),
                    sp.zeros(self.B.rows, 1))
            M = self.operator(u)
            if M.charpoly().sqf_part().degree() == b:
                return u, M
        raise ValueError("no separator found, check the mathematical hypotheses")

    def projectors(self):
        """Real spectral projectors, using exact algebraic numbers.

        For large characteristic polynomials, calling separator alone and
        keeping the rational operator may be cheaper.
        """
        _, M = self.separator()
        p = M.charpoly().sqf_part()
        roots = sp.Poly(p.as_expr(), *p.gens).real_roots()
        if len(roots) != self.blocks:
            raise ValueError("unexpected spectrum")
        identity = sp.eye(M.rows)
        answer = []
        for a in roots:
            # Evaluate (p(z)/(z-a))(M) by synthetic division and Horner.
            coeff = sp.S.One
            value = identity
            for c in p.all_coeffs()[1:-1]:
                coeff = c + a * coeff
                value = M * value + coeff * identity
            P = value / p.diff().eval(a)
            answer.append(sp.ImmutableMatrix(P.applyfunc(sp.simplify)))
        return tuple(answer)


def split4_from_jet(e, derivative):
    """Use only the 4-jet. derivative(I) gives the unscaled partial of H at e.

    I is a sorted tuple of 0-based coordinate indices, possibly repeated.
    The empty tuple requests H(e). The caller supplies a consistent jet of a
    positive-degree homogeneous form hyperbolic at e.
    """
    e = tuple(_rational(x) for x in e)
    n = len(e)
    if not n:
        raise ValueError("empty space")
    h0 = _rational(derivative(()))
    if not h0:
        raise ValueError("H(e) must be nonzero")

    @lru_cache(None)
    def ratio(I):
        return _rational(derivative(I)) / h0 if I else sp.S.One

    @lru_cache(None)
    def log_partial(I):
        # Apply the product rule to H_i = (log|H|)_i H. Positions, not
        # distinct coordinate values, must be counted for repeated indices.
        result = ratio(I)
        slots = range(1, len(I))
        for k in range(1, len(I)):
            for S in combinations(slots, k):
                rest = (I[0],) + tuple(I[j] for j in slots if j not in S)
                result -= log_partial(rest) * ratio(tuple(I[j] for j in S))
        return result

    def tensor_slice(*prefix):
        return sp.ImmutableMatrix(n, n, lambda i, j: log_partial(
            tuple(sorted(prefix + (int(i), int(j))))))

    B = -tensor_slice()
    if any(B[:k, :k].det() <= 0 for k in range(1, n + 1)):
        raise ValueError("the theorem requires positive definite B")
    inverse = B.inv()
    L = tuple(inverse * tensor_slice(i) / 2 for i in range(n))
    if sum((x * M for x, M in zip(e, L)), sp.zeros(n)) != sp.eye(n):
        raise ValueError("jet fails the homogeneity test L_e = I")
    D = sp.zeros(n)
    for i in range(n):
        for j in range(i, n):
            D[i, j] = D[j, i] = (
                -(inverse * tensor_slice(i, j)).trace() / 2
                - 3 * (L[i] * L[j]).trace())
    if D * sp.Matrix(e) != sp.zeros(n, 1) or D.is_positive_semidefinite is False:
        raise ValueError("jet fails a necessary condition for the theorem")
    return Splitting(B, sp.ImmutableMatrix(D), L,
                     tuple(sp.ImmutableMatrix(v) for v in D.nullspace()))


def split4(H, variables, e):
    """Return the fourth-order splitting data for a rational form at e.

    Example:
        x, y = sp.symbols('x y')
        split4(x*y*(x+y), (x, y), (1, 1)).blocks  # 1
    """
    xs = tuple(variables)
    e = tuple(_rational(z) for z in e)
    if (not xs or len(e) != len(xs) or len(set(xs)) != len(xs)
            or any(not isinstance(x, sp.Symbol) for x in xs)):
        raise ValueError("expected distinct symbols and one coordinate per symbol")
    H = H.as_expr() if isinstance(H, sp.Poly) else H
    if not isinstance(H, sp.Expr) or H.has(sp.Float):
        raise ValueError("use a SymPy polynomial with exact rational coefficients")
    poly = sp.Poly(H, *xs, domain=sp.QQ)
    if poly.is_zero or not poly.is_homogeneous or poly.total_degree() == 0:
        raise ValueError("a nonconstant homogeneous polynomial is required")
    point = dict(zip(xs, e))

    @lru_cache(None)
    def partial(I):
        return partial(I[:-1]).diff(xs[I[-1]]) if I else poly

    return split4_from_jet(e, lambda I: partial(I).eval(point))
