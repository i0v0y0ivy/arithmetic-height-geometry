"""Independent exact full truth tables and exhaustive cut/permutation audit."""
from recover import recover
from itertools import product, permutations
from fractions import Fraction as F
from random import Random
from math import factorial


def calc(order, on, S, scale=1):
    a, b = (scale, 0)
    for i in order:
        if i in S:
            u, v, w, z = on[i]
            a, b = (a * u + b * w, a * v + b * z)
    return a


def rank2(A):
    # The top left is the constant 1. Eliminate once and check rank<=1.
    assert A[0][0] == 1
    rep = None
    for row in A[1:]:
        v = [x - y * row[0] for x, y in zip(row[1:], A[0][1:])]
        if rep is None:
            if any(v):
                rep = v
                k = next((j for j, x in enumerate(v) if x))
        elif any((rep[k] * x != v[k] * y for x, y in zip(v, rep))):
            return 3
    return 1 if rep is None else 2


def check(order, on, exhaust=True, scan=None):
    n = len(order)
    V = tuple(range(1, n + 1))
    allbits = (1 << n) - 1
    Y = [calc(order, on, [i for i in V if k >> i - 1 & 1]) for k in range(allbits + 1)]

    def ask(t):
        return Y[sum((1 << i - 1 for i in t))]
    result = recover(n, ask, scan)
    assert sorted(result['order']) == list(V)
    for k, v in enumerate(Y):
        t = [i for i in V if k >> i - 1 & 1]
        assert calc(result['order'], result['on'], t, result['scale']) == v, (order, on, result, t, v)

    def subs(x):
        r = [0]
        for j in V:
            if x >> j - 1 & 1:
                r += [a + (1 << j - 1) for a in r]
        return r
    # Each cut rank is capped at three. This suffices to distinguish widths one and two.
    ranks = {}
    for k in range(1 << n - 1):
        ranks[k] = ranks[allbits ^ k] = rank2([[Y[i + j] for j in subs(allbits ^ k)] for i in subs(k)])
    width = max((ranks[1 << i - 1] for i in V))
    assert result['width'] == width, (order, on, result)
    label = {i: j for j, bl in enumerate(result['blocks']) for i in bl}
    if exhaust:
        count = 0
        for p in permutations(V):
            valid = True
            m = 0
            for i in p:
                m |= 1 << i - 1
                if ranks[m] > width:
                    valid = False
                    break
            sig = [label[i] for i in p if i in label]
            pred = sig == sorted(sig) or sig[::-1] == sorted(sig)
            assert pred == valid, (order, on, result, p)
            count += valid
    else:
        dp = [1] + [0] * allbits
        for k in range(1, allbits + 1):
            if ranks[k] <= width:
                dp[k] = sum((dp[k ^ b] for b in [1 << j for j in range(n)] if k & b))
        count = dp[-1]
    assert count == result['count'], (order, on, result, count)
    return result


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Python assertions needed')
    rnd = Random(317262)
    P = list(product([0, 1], repeat=3))
    for n in [4, 5]:
        order = list(range(1, n + 1))
        for idx, mats in enumerate(product(P, repeat=n)):
            rnd.shuffle(order)
            check(order, {i: (0, *v) for i, v in zip(order, mats)}, True)
        print(f'n={n} centered chains={idx + 1} full tables and {factorial(n)} orders per chain', flush=True)
    print('Total centered chains checked: 36,864.')
    for n, runs in [(6, 400), (7, 100), (8, 100)]:
        for rep in range(runs):
            O = list(range(1, n + 1))
            rnd.shuffle(O)

            def r():
                return rnd.choice([-1, 0, 0, 1, 2])
            on = {i: (r(), r(), r(), r()) for i in O}
            rnd.shuffle(O)
            scan = O[:]
            rnd.shuffle(scan)
            check(O, on, n <= 7, scan)
        print(f'n={n} signed cases={runs} full tables, all cuts,', 'all orders' if n <= 7 else 'subset count', flush=True)
    for r in range(20):
        O = list(range(1, 7))
        rnd.shuffle(O)
        M = {i: tuple((F(rnd.randint(-2, 2), rnd.randint(1, 4)) for _ in range(4))) for i in O}
        check(O, M)
    print('20 rational six-label cases verified.')
