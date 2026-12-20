"""AHG-08. Two directions and two exact ranks, for finite rational input.

Supply commuting rational multiplication matrices starting with the identity,
column coordinates a, and the coefficients of a linear reading. The reachable
cyclic subspace is the ideal Aa. The routine checks separation there. It does
not infer finite dimensionality from a finite prefix of an infinite sequence.
"""
from itertools import combinations, combinations_with_replacement
from typing import NamedTuple

from sympy import Matrix, eye, symbols, zeros
from sympy.polys.matrices import DomainMatrix

__all__ = ["ranks", "pairing", "sample_hankel", "demo", "Ranks"]


class Ranks(NamedTuple):
    hankel: int
    ideal: int
    cutoff: int | None


def _vector(v, n):
    x = Matrix(v)
    if x.shape == (1, n):
        x = x.T
    if x.shape != (n, 1) or any(a.is_Rational is not True for a in x):
        raise ValueError("expected a vector of exact rational entries")
    return x


def _inputs(generators, a, reading):
    mats = tuple(Matrix(M) for M in generators)
    if not mats or not mats[0].rows or mats[0] != eye(mats[0].rows):
        raise ValueError("first matrix must be a nonempty identity")
    n = mats[0].rows
    if any(M.shape != (n, n) or any(c.is_Rational is not True for c in M)
           for M in mats):
        raise ValueError("expected square rational matrices of the same size")
    if any(U*V != V*U for U, V in combinations(mats, 2)):
        raise ValueError("generators must commute")
    return mats, _vector(a, n), _vector(reading, n).T


def _pairing(mats, seed, row, cutoff):
    # Include the empty word. Multiplication by 1 only duplicates rows.
    if type(cutoff) is not int or cutoff < 0:
        raise ValueError("cutoff must be a nonnegative integer")
    rows, cols = [row], [seed]
    for k in range(1, cutoff + 1):
        for word in combinations_with_replacement(range(1, len(mats)), k):
            r, v = row, seed
            for i in word:
                r, v = r*mats[i], mats[i]*v
            rows.append(r)
            cols.append(v)
    return Matrix.vstack(*rows)*Matrix.hstack(*cols)


def pairing(generators, a, reading, cutoff):
    """Exact moment matrix, words through cutoff on each side, omitting 1."""
    return _pairing(*_inputs(generators, a, reading), cutoff)


def _closure(mats, v):
    base = v
    while True:
        block = Matrix.hstack(base, *(M*base for M in mats[1:]))
        new = Matrix.hstack(*block.columnspace())
        if base.cols == new.cols:
            return new
        base = new


def ranks(generators, a, reading):
    """Return (generic Hankel rank, dim Aa, sufficient two-sided word cutoff).

    The generic cyclic degree r is the column rank of a, Xa, ..., X^(n-1)a
    over Q(X). The theorem gives rank H=2r, and we independently evaluate
    the moment matrix through r-1 and compare to the full reachable space.
    """
    mats, seed, row = _inputs(generators, a, reading)
    if seed.is_zero_matrix:
        return Ranks(0, 0, None)
    n = seed.rows
    basis = _closure(mats, seed)
    if row.is_zero_matrix:
        raise ValueError("reading does not separate the cyclic space")
    obs = _closure(tuple(M.T for M in mats), row.T)
    if (obs.T * basis).rank() != basis.cols:
        raise ValueError("reading does not separate the cyclic space")
    var = symbols("x0:" + str(len(mats)))
    X = sum((v*M for v, M in zip(var, mats)), zeros(n))
    powers = [seed]
    for _ in range(1, basis.cols):
        powers.append((X*powers[-1]).applyfunc(lambda f: f.expand()))
    r = DomainMatrix.from_Matrix(Matrix.hstack(*powers)).to_field().rank()
    ideal = _pairing(mats, seed, row, r-1).rank()
    if ideal != basis.cols:
        raise ArithmeticError("cutoff rank does not match the reachable dimension")
    return Ranks(2*r, ideal, r-1)


def sample_hankel(generators, a, reading, x, y, size):
    """A finite Hankel block at rational directions, possibly of lowered rank."""
    mats, seed, row = _inputs(generators, a, reading)
    if type(size) is not int or size < 1:
        raise ValueError("size must be a positive integer")
    def combine(t):
        return sum((c*M for c, M in zip(_vector(t, len(mats)), mats)), zeros(seed.rows))
    X, Y = combine(x), combine(y)
    curr = y_power = seed
    c = []
    for _ in range(2*size-1):
        c.append((row*curr)[0])
        y_power = Y*y_power
        curr = X*curr + y_power
    return Matrix(size, size, lambda i, j: c[i+j])


def demo():
    """Q[u,v]/(u^2,v^2), basis 1,u,v,uv. Return Ranks(6,4,2)."""
    U, V = zeros(4), zeros(4)
    U[1, 0] = U[3, 2] = V[2, 0] = V[3, 1] = 1
    return ranks((eye(4), U, V), (1, 0, 0, 0), (1, 0, 0, 1))
