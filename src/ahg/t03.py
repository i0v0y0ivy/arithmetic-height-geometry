"""AHG 03. Recover a norm-square model in known coordinates.

The first coordinate vector is the marked unit. The sample callback H(v)
receives v=(1,2*a2,...,2*ad) and returns the height relative to the origin.
Universal table hypotheses and the choice of basis are external inputs.
"""
from math import isqrt
import sympy as sp


def _simplex(k, remaining):
    if k == 0:
        yield ()
    else:
        for j in range(remaining + 1):
            for tail in _simplex(k - 1, remaining - j):
                yield (j,) + tail


def second_rank(form, variables):
    """Rank of the coefficient matrices of grad(Q)grad(Q)^T-Q Hess(Q)."""
    xs = tuple(variables)
    q = sp.Poly(form, *xs, domain=sp.QQ).as_expr()
    if q == 0:
        raise ValueError("expected a nonzero form")
    g = sp.Matrix([q.diff(x) for x in xs])
    m = g * g.T - q * sp.hessian(q, xs)
    rows = [sp.Poly(m[i, j], *xs, domain=sp.QQ).as_dict()
            for i in range(len(xs)) for j in range(i, len(xs))]
    powers = sorted(set().union(*rows))
    if not powers:
        return 0
    return sp.Matrix([[row.get(p, 0) for p in powers] for row in rows]).rank()


def recover(d, H):
    """Return a dict with form, rank, left multiplication and field certificate.

    For ranks >= 2*d, left and primitive_polynomial are None. A low rank
    candidate is checked by an exact norm identity and a primitive generator.
    Inconsistent samples can raise ValueError. The certificate concerns the
    interpolated form, never an unobserved value of the callback.
    """
    if type(d) is not int or d < 1:
        raise ValueError("d must be a positive integer")
    xs = sp.symbols(f"x0:{d}")
    powers = list(_simplex(d-1, 2*d))
    vals = []
    for a in powers:
        v = (1,) + tuple(2*j for j in a)
        n = sp.sympify(H(v))
        if not n.is_Integer or n <= 0 or isqrt(int(n))**2 != n:
            raise ValueError("sample values must be positive integer squares")
        vals.append(n)
    if vals[0] != 1:
        raise ValueError("the marked unit must have height 1")

    # Multivariate Newton coefficients on the simplex. The chosen order
    # puts every componentwise predecessor before the current index.
    diff = []
    q = 0
    for a, v in zip(powers, vals):
        for b, c in zip(powers, diff):
            if all(i >= j for i, j in zip(a, b)):
                v -= c * sp.prod(sp.binomial(i, j) for i, j in zip(a, b))
        diff.append(v)
        term = v * xs[0]**(2*d - sum(a))
        for x, j in zip(xs[1:], a):
            term *= sp.prod(x/2 - k*xs[0] for k in range(j)) / sp.factorial(j)
        q += term
    q = sp.expand(q)
    r = second_rank(q, xs)
    out = dict(variables=xs, form=sp.factor(q), samples=len(vals), rank=r,
               left=None, generator=None, primitive_polynomial=None)
    if r >= 2*d:
        return out
    if r != d:
        raise ValueError("rank is incompatible with the table hypotheses")
    e = {x: int(i == 0) for i, x in enumerate(xs)}
    g = sp.Matrix([q.diff(x) for x in xs])
    m = g * g.T - q * sp.hessian(q, xs)
    m0 = m.subs(e)
    if not m0.det():
        raise ValueError("degenerate Hessian at unit")
    inv = m0.inv()
    # At Q(e)=1, the derivative of M/Q^2 is dM-2 M dQ.
    left = tuple(sp.ImmutableMatrix(-inv * (m.diff(x).subs(e)
                  - 2*m0*q.diff(x).subs(e))/2) for x in xs)
    product = sum((x * a for x, a in zip(xs, left)), sp.zeros(d))
    if (left[0] != sp.eye(d) or product[:, 0] != sp.Matrix(xs)
            or any(a*b != b*a for a in left for b in left)
            or sp.expand(product.det()**2-q) != 0):
        raise ValueError("failed multiplication or norm check")

    # At most (d-1)*binomial(d,2) exceptional t in a number field,
    # since each pair of embeddings gives a nonzero difference polynomial.
    z = sp.Symbol("T")
    for t in range((d-1)*d*(d-1)//2 + 1):
        coords = tuple(t**i for i in range(d))
        element = product.subs(dict(zip(xs, coords)))
        f = sp.Poly(element.charpoly(z).as_expr(), z, domain=sp.QQ)
        if f.is_sqf:
            if not f.is_irreducible:
                raise ValueError("the candidate algebra is not a field")
            out.update(left=left, generator=coords,
                       primitive_polynomial=f.as_expr())
            return out
    raise ValueError("no primitive generator for a separable field")


def cubic(v):
    """Norm squared on the basis (1, theta, theta^2), theta^3=2."""
    x, y, z = v
    return (x**3 + 2*y**3 + 4*z**3 - 6*x*y*z)**2


def boundary(v):
    """The sharp rank-2d example, omitting the mixed term."""
    x, y, z = v
    return (x**3 + 2*y**3 + 4*z**3)**2
