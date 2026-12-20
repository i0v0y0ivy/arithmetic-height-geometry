"""The randomized lower-bound family, verified directly for n=4..8."""
from itertools import permutations, combinations
from collections import Counter
from math import comb
from audit import calc, rank2
if not __debug__:
    raise RuntimeError('Enable assertions')


def subs(W):
    return [a for k in range(len(W) + 1) for a in combinations(W, k)]


for n in range(4, 9):
    V = list(range(1, n + 1))
    pos = Counter()
    num = 0
    win = 0

    for L, D, U, R in permutations(V, 4):
        num += 1
        order = [L, D, U, R]
        A = {L: (0, 1, 0, 0), D: (0, 0, 0, 1), U: (0, 1, 0, 0), R: (0, 0, 1, 0)}
        T = {t: calc(order, A, t) for t in subs(sorted(order))}
        positive = {k for k, x in T.items() if k and x}
        assert positive == {tuple(sorted(t)) for t in [(L, R), (U, R), (L, D, R)]}
        pos.update(positive)
        seq = sorted(order)
        Z = [[T[tuple(sorted(a + b))] for b in subs(seq[2:])] for a in subs(seq[:2])]
        win += rank2(Z) <= 2
    assert num == 3 * win and max(pos.values()) * comb(n, 2) == 2 * num
    print(n, 'ordered placements', num, 'optimal for fixed output', win, 'maximum hits per query', max(pos.values()))


def three_examples():
    from normalized import recover_both

    e12 = (0, 1, 0, 0)
    e21 = (0, 0, 1, 0)
    e22 = (0, 0, 0, 1)
    zero = (0, 0, 0, 0)
    labels = (1, 2, 3, 4)
    low_data, minimizers = [], []
    for order, middle, expected in [
        (labels, e22, (8, 2)),
        ((3, 2, 1, 4), e22, (8, 2)),
        (labels, zero, (24, 16)),
    ]:
        on = dict(zip(labels, (e12, middle, e12, e21)))
        table = {s: calc(order, on, s) for s in subs(labels)}
        low_data.append({s: y for s, y in table.items() if len(s) <= 2})
        good = set()
        for perm in permutations(labels):
            # In four variables only the middle cut can have rank > 2.
            cut = [[table[tuple(sorted(a+b))] for b in subs(perm[2:])]
                   for a in subs(perm[:2])]
            if rank2(cut) <= 2:
                good.add(perm)
        result = recover_both(4, table.__getitem__)
        assert len(good) == result['count']
        assert (result['count'], result['N_I']) == expected
        minimizers.append(good)
    assert low_data[0] == low_data[1] == low_data[2]
    assert minimizers[0].isdisjoint(minimizers[1])
    print("Identical pair data, disjoint sets of optima. Counts (8,2), (8,2), (24,16).")


three_examples()
