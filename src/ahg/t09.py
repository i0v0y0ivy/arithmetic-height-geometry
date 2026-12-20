"""AHG 09. Dimension-layer multiplicities from moments and marked matrices.

Supply one layer after generic projection. The routine does not compute the
dimension filtration, certify genericity of a projection, or produce a primary
decomposition. Matrix entries can be exact rationals or rational functions
in independent SymPy symbols. All routines use exact algebraic operations.
"""
from dataclasses import dataclass
from operator import index

import sympy as sp


def _integer(v, minimum=0):
    try:
        n = index(v)
    except TypeError as exc:
        raise ValueError("an exact integer is required") from exc
    if isinstance(v, bool) or n < minimum:
        raise ValueError(f"expected integer >= {minimum}")
    return n


def recover_degrees(moments):
    """Return {local multiplicity: sum of degrees} from N_1,...,N_h.

    Here h=N_1, and extra moments are checked. For an explicitly empty layer
    use [0]. Integer Newton recursion recovers prod(1-m*z)**degree[m].
    """
    N = [_integer(v) for v in moments]
    if not N:
        raise ValueError("supply at least N_1")
    h = N[0]
    if len(N) < h:
        raise ValueError("at least h=N_1 moments are required")
    coeff = [1]
    for k in range(1, h + 1):
        q, r = divmod(-sum(N[i-1]*coeff[k-i] for i in range(1, k+1)), k)
        if r:
            raise ValueError("nonintegral Newton coefficients")
        coeff.append(q)
    while coeff[-1] == 0:
        coeff.pop()
    groups = {}
    for m in range(1, h + 1):
        while len(coeff) > 1:
            # Synthetic division by 1 - m*z, constant coefficient first.
            part = [1]
            for a in coeff[1:-1]:
                part.append(a + m*part[-1])
            if coeff[-1] + m*part[-1]:
                break
            groups[m] = groups.get(m, 0) + 1
            coeff = part
    if coeff != [1] or any(
            sum(d*m**j for m, d in groups.items()) != value
            for j, value in enumerate(N, 1)):
        raise ValueError("moments incompatible with positive integral multiplicities")
    return groups


def _normal(M):
    return M.applyfunc(sp.cancel)


def _generators(matrices):
    mats = tuple(sp.Matrix(A) for A in matrices)
    if not mats:
        raise ValueError("supply at least one generator, e.g. the identity")
    h = mats[0].rows
    if any(A.shape != (h, h) for A in mats):
        raise ValueError("generators must be square of the same size")
    symbols = sorted(set().union(*(A.free_symbols for A in mats)), key=sp.default_sort_key)
    field = sp.QQ.frac_field(*symbols) if symbols else sp.QQ
    for A in mats:
        for v in A:
            if v.has(sp.Float):
                raise ValueError("floating-point data are not exact")
            try:
                field.from_sympy(v)
            except (ValueError, TypeError, sp.polys.polyerrors.CoercionFailed) as exc:
                raise ValueError("use rational functions over Q") from exc
    for i, A in enumerate(mats):
        for B in mats[:i]:
            if _normal(A*B-B*A) != sp.zeros(h):
                raise ValueError("the generators must commute")
    return mats, h


@dataclass(frozen=True)
class Layer:
    """Regular matrices on E for the marked generators and for the weight."""
    h: int
    generators: tuple
    weight: sp.ImmutableMatrix

    def trace(self, j, powers=None):
        """Return T_j(prod_i x_i**powers[i]). Omit powers for N_j."""
        j = _integer(j, 1)
        M = self.weight**j
        if powers is not None:
            powers = tuple(_integer(k) for k in powers)
            if len(powers) != len(self.generators):
                raise ValueError("one exponent per generator is required")
            for A, k in zip(self.generators, powers):
                M = M * (A**k)
        return sp.cancel(M.trace())

    def grouped_degrees(self):
        return recover_degrees([self.trace(j) for j in range(1, self.h+1)]
                               if self.h else [0])


def layer_from_matrices(matrices):
    """Compress commuting generator matrices on M to their reduced algebra E.

    Uses the marked first trace, without tensor powers. The basis for E is
    chosen by independent columns of the trace matrix on the image algebra.
    """
    mats, h = _generators(matrices)
    if not h:
        Z = sp.ImmutableMatrix(sp.zeros(0))
        return Layer(0, tuple(Z for _ in mats), Z)
    basis = [sp.eye(h)]
    span = basis[0].reshape(h*h, 1)
    k = 0
    while k < len(basis):
        for A in mats:
            v = _normal(A*basis[k])
            trial = span.row_join(v.reshape(h*h, 1))
            if trial.rank() > len(basis):
                basis.append(v)
                span = trial
        k += 1

    def pairing(entries):
        return sp.Matrix(len(entries), len(entries),
                         lambda i, j: sp.cancel((entries[i]*entries[j]).trace()))

    gram = pairing(basis)
    pivots = gram.rref()[1]
    E = [basis[i] for i in pivots]
    inv = gram.extract(pivots, pivots).inv()

    def regular(A):
        # Column j holds the coefficients of A*E_j in the trace quotient.
        moments = sp.Matrix(len(E), len(E),
                            lambda i, j: sp.cancel((E[i]*A*E[j]).trace()))
        return sp.ImmutableMatrix(_normal(inv*moments))

    regular_basis = [regular(A) for A in E]
    rhs = sp.Matrix([A.trace() for A in E])
    coeff = pairing(regular_basis).inv()*rhs
    weight = _normal(sum((c*A for c, A in zip(coeff, regular_basis)),
                         sp.zeros(len(E))))
    return Layer(h, tuple(regular(A) for A in mats), sp.ImmutableMatrix(weight))
