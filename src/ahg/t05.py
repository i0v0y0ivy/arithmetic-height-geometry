"""Seven nonnegative terms of the stable diagonal length for monomial orders.

For a prime p, put t**d = p, b_i = p**levels[i] * t**i and A = sum Z_p b_i.
The positive-index levels must attain their minimum at 1 and must define
a subring.  The optional direct layers are computed independently by integral
Hermite reduction.  This implementation is for small exact examples.
"""
from operator import index

from sympy import GF, Matrix, eye, isprime, kronecker_product, symbols, zeros
from sympy.matrices.normalforms import hermite_normal_form
from sympy.polys.matrices import DomainMatrix


def _integer(x):
    if isinstance(x, bool):
        raise ValueError("Integer required")
    try:
        return index(x)
    except TypeError as error:
        raise ValueError("Integer required") from error


def _vp(n, p):
    if not n:
        raise ArithmeticError("Expected a nonzero determinant")
    exponent = 0
    while n % p == 0:
        n //= p
        exponent += 1
    return exponent


def _special_fibre(p, exponents):
    """Hilbert layers and Jordan columns over the generic residue field."""
    d = len(exponents)
    radical = set(range(1, d))
    support = set(range(d))
    hilbert = []
    while support:
        nxt = {(i+j) % d for i in radical for j in support if exponents[i][j] == 0}
        if not nxt < support:
            raise ArithmeticError("Radical filtration did not decrease")
        hilbert.append(len(support) - len(nxt))
        support = nxt

    # Multiplication by sum X_i b_i, i>0. Use indeterminates, not random points.
    field = GF(p).frac_field(*symbols(f"x1:{d}"))
    rows = [[field.zero for j in range(d)] for i in range(d)]
    for i in radical:
        for j in range(d):
            if exponents[i][j] == 0:
                rows[(i+j) % d][j] = field.gens[i-1]
    generic = DomainMatrix.from_list(rows, field)
    power = generic
    prev = d
    columns = []
    while prev:
        rank = power.rank()
        if not 0 <= rank < prev:
            raise ArithmeticError("Nilpotent rank did not decrease")
        columns.append(prev-rank)
        prev = rank
        if prev:
            power = power * generic
    return tuple(hilbert), tuple(columns)


def _direct_layers(p, exponents, count):
    """I has basis b_i tensor b_j - 1 tensor b_i b_j, i>0, 0<=j<d."""
    if not count:
        return ()
    d = len(exponents)
    m = d*(d-1)
    lift = zeros(d*d, m)
    lift[d:, :] = eye(m)
    for i in range(1, d):
        for j in range(d):
            lift[(i+j) % d, (i-1)*d+j] = -(p**exponents[i][j])
    ops = []
    for i in range(1, d):
        mul = zeros(d, d)
        for j in range(d):
            mul[(i+j) % d, j] = p**exponents[i][j]
        delta = kronecker_product(mul, eye(d)) - kronecker_product(eye(d), mul)
        ops.append(delta[d:, :] * lift)
    lattice = eye(m)
    val = 0
    layers = []
    for _ in range(count):
        step = Matrix.hstack(*(op*lattice for op in ops))
        lattice = hermite_normal_form(step)
        current = _vp(int(lattice.det()), p)
        layers.append(current-val)
        val = current
    return tuple(layers)


def split(p, levels, n=0):
    """Compute (T, W_ram, C, G, E_H, E_J, E_gt1) and n direct layer lengths.

    Example: split(2, [0, 1, 1, 2, 1, 1], 3)['terms'] gives
    (5, 6, 10, 2, 12, 2, 4). n=0 skips the independent lattice calculation.
    """
    p, n = _integer(p), _integer(n)
    a = tuple(_integer(x) for x in levels)
    d = len(a)
    if not isprime(p) or n < 0 or d < 2:
        raise ValueError("Require a prime, n >= 0 and at least two levels")
    if a[0] != 0 or min(a[1:]) != a[1] or a[1] < 0:
        raise ValueError("Require a_0 = 0 and 0 <= a_1 <= a_j for j > 0")
    exponents = [[a[i]+a[j]+(i+j)//d-a[(i+j) % d] for j in range(d)]
                 for i in range(d)]
    if min(map(min, exponents)) < 0:
        raise ValueError("The indicated lattice is not closed under multiplication")

    hilbert, columns = _special_fibre(p, exponents)
    eh = sum(h*(h-1) for h in hilbert)
    ej = sum(b*b for b in columns) - sum(h*h for h in hilbert)
    # The conductor begins just above the largest missing exponent.
    c = max(i+d*level for i, level in enumerate(a)) - d + 1
    g = 2*sum(a)-c
    # b_1 realizes every minimal contact order because a_i >= a_1 (i>0).
    # Hence the generic monogenic index equals the index of Z_p[b_1].
    index_length = sum(i*a[1]-level for i, level in enumerate(a))
    higher = 2*index_length-eh-ej
    t, wild = d-1, d*_vp(d, p)
    terms = (t, wild, c, g, eh, ej, higher)
    if min(terms) < 0:
        raise ArithmeticError("A defect is negative")
    bound = max(1, d*(d-1)//2-1)
    layers = _direct_layers(p, exponents, n)
    stable = sum(terms)
    if any(v > stable or (j >= bound and v != stable)
           for j, v in enumerate(layers, 1)):
        raise ArithmeticError("The lattice computation disagrees with the formula")
    return dict(terms=terms, stable=stable, layers=layers, bound=bound,
                hilbert=hilbert, jordan=columns, disc_valuation=t+wild+c+g)
