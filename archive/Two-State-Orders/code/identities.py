"""Exact symbolic checks. Run separately with SymPy."""
import sympy as s
from itertools import product
from audit import rank2, calc
from recover import recover
if not __debug__:
    raise RuntimeError('Enable assertions')
x, y = s.symbols('x y')
p, q, r, t, u, v = s.symbols('p q r t u v')
A = s.Matrix([[0, x], [0, 0]])
B = s.Matrix([[0, p], [q, r]])
C = s.Matrix([[0, t], [u, v]])
D = s.Matrix([[0, 0], [y, 0]])


def H(S):
    T = tuple((i for i in range(4) if i not in S))

    def row(U, V):
        bits = dict(zip(S + T, U + V))
        M = s.eye(2)
        for j, F in enumerate([A, B, C, D]):
            if bits[j]:
                M = M * F
        return M[0, 0]
    W = list(product([0, 1], repeat=2))
    return s.Matrix([[row(U, V) for V in W] for U in W])
K = B * C - C * B
for j in (1, 2, 3):
    h = H((0, j))
    det = s.factor(h.det())
    assert s.expand(det - (0 if j == 1 else -x * x * y * y * K.det())) == 0
b, c = s.symbols('b c')
assert s.expand(K.det().subs({p: b, q: b, r: -1, t: c, u: c, v: -1}) - (b - c) ** 2) == 0
print('Symbolic determinants and the squared-difference specialization verified.')
M = {1: (1, 1, 0, 1), 2: (1, 0, 0, 2), 3: (1, 1, 0, 1), 4: (1, 0, 1, 1)}
V = [1, 2, 3, 4]
W = list(product([0, 1], repeat=2))
for j in (2, 3, 4):
    L = [1, j]
    R = [i for i in V if i not in L]
    T = s.Matrix([[calc(V, M, {i for i, z in zip(L + R, a + b) if z}) for b in W] for a in W])
    assert T.det() == 0 and T.rank() == (2 if j == 2 else 3)
print('All three determinants vanish, with exact cut ranks 2, 3, 3.')
for m in range(2, 7):
    n = 2 * m

    def f(mask):
        return 1 + (mask >> n - 1 & 1) * ((mask & 1) * (1 << (mask & (1 << m) - 2).bit_count()) + (mask >> m & (1 << m - 1) - 1).bit_count())
    r = recover(n, lambda S: f(sum((1 << i - 1 for i in S))))
    assert r['count'] == 2 * s.factorial(m) ** 2

    def subsets(k):
        a = [0]
        for i in range(n):
            if k >> i & 1:
                a += [b + (1 << i) for b in a]
        return a
    full = (1 << n) - 1
    nodes = {0}
    for mask in range(1, full):
        if not any((mask ^ 1 << i in nodes for i in range(n) if mask >> i & 1)):
            continue
        a, b = (subsets(mask), subsets(full ^ mask))
        if rank2([[f(i | j) for j in b] for i in a]) <= 2:
            nodes.add(mask)
    print('n', n, 'exact proper nonempty low sets reached', len(nodes) - 1)
    assert len(nodes) - 1 == (1 << m + 2) - 6
