"""Exact point recovery for the normalized two-state switch family.
Python 3.10+. ask(S) is f on labels in sorted tuple S (labels 1..n).
Only n, the family promise, and the point interface are used.
"""
from fractions import Fraction as F
from math import factorial, prod
from itertools import combinations
from collections import Counter, deque


def need(flag):
    if not flag:
        raise ValueError('Two-state identity violated')


def recover(n, ask, seed_order=None):
    """Infer an identity-off representation and all optimal ordinary orders.

    seed_order specifies only the scan order. The sorted tuple sent to ask()
    has at most three labels. Exact integer or Fraction replies are required.
    The returned blocks may be read forwards or backwards, with independent
    internal permutations. Free labels can be inserted at any positions.
    """
    V = tuple(range(1, n + 1))
    scan = tuple(seed_order) if seed_order is not None else V
    need(sorted(scan) == list(V))
    cache = {}
    stats = {}

    def query(t):
        k = tuple(sorted(t))
        if k not in cache:
            need(len(k) <= 3 and len(set(k)) == len(k))
            cache[k] = F(ask(k))
        return cache[k]
    g = query(())
    need(g != 0)
    a = {i: query((i,)) / g for i in V}
    pair = {}
    triple = {}

    def C(i, j):
        key = (min(i, j), max(i, j))
        if key not in pair:
            pair[key] = query(key) / g - a[i] * a[j]
        return pair[key]

    def T(i, j, k):
        key = tuple(sorted((i, j, k)))
        if key not in triple:
            triple[key] = query(key) / g - a[i] * a[j] * a[k] - a[i] * C(j, k) - a[j] * C(i, k) - a[k] * C(i, j)
        return triple[key]

    def snap(name):
        stats[name] = len(cache)

    def pack(width, blocks, free, N):
        order = [i for b in blocks for i in b] + free
        need(sorted(order) == list(V))
        count = factorial(n)
        if len(blocks) > 1:
            count = count // factorial(n - len(free)) * 2 * prod((factorial(len(b)) for b in blocks))
        on = {}
        for i in V:
            p, q, r = N.get(i, (0, 0, 0))
            on[i] = [a[i], F(p), F(q), a[i] + r]
        snap('total')
        return dict(scale=g, width=width, count=count, blocks=blocks, free=free, order=order, on=on, queries=len(cache), weights=[sum((len(k) == w for k in cache)) for w in range(4)], stages=stats)
    # Find a nonzero centered pair and a resolved quartet containing it.
    s = next(((i, j) for i, j in combinations(scan, 2) if C(i, j)), None)
    snap('pair')
    if s is None:
        return pack(1, [], list(V), {})

    def bad(i, j, k, l):
        x, y, z = (C(i, k), C(i, l), T(i, k, l))
        u, v, w = (C(j, k), C(j, l), T(j, k, l))
        return x * v != y * u or x * w != z * u or y * w != z * v

    def low(i, j, k, l):
        return not (bad(i, j, k, l) or bad(k, l, i, j))

    def quartet(i, j, k, l):
        if low(i, j, k, l):
            if low(i, k, j, l):
                return None
            return ((i, j), (k, l))
        if low(i, k, j, l):
            return ((i, k), (j, l))
        need(low(i, l, j, k))
        return ((i, l), (j, k))
    witness = None
    for i, j in combinations([x for x in scan if x not in s], 2):
        witness = quartet(*s, i, j)
        if witness:
            break
    snap('quartet')

    def anchor(A, B):
        # Both pairs unordered. Choose the direction with A on the left.
        u0, u1 = A
        v0, v1 = B

        def joins(x, b):
            return low(x, b, v0, v1) and (not low(x, v0, b, v1))
        U = set(A)
        for x in V:
            if x not in A + B and (joins(x, u0) or joins(x, u1)):
                U.add(x)
        t = next((z for z in B if C(u0, z) or C(u1, z)))
        P = sorted((x for x in U if C(x, t)))
        if len(P) == 1:
            return P[0]

        def edge(i, j):
            d = C(i, t) * C(j, t)
            return (C(i, j) / d, T(i, j, t) / d)
        # Peel monochromatic stars, then use profiles to reject late candidates.
        star = {i: Counter() for i in P}
        for i, j in combinations(P, 2):
            e = edge(i, j)
            star[i][e] += 1
            star[j][e] += 1
        pending = deque((i for i in P if len(star[i]) == 1))
        mixed = sum((len(star[i]) > 1 for i in P))
        alive = set(P)
        while mixed:
            i = pending.popleft()
            alive.remove(i)
            for j in alive:
                e = edge(i, j)
                d = star[j]
                b = len(d)
                d[e] -= 1
                if d[e] == 0:
                    del d[e]
                if b > 1 and len(d) == 1:
                    mixed -= 1
                    pending.append(j)
        H = sorted(alive)
        need(len(H) >= 2)
        color = edge(*H[:2])
        keep = set(H)
        for z in V:
            if z in alive or z == t:
                continue
            profile = {x: (C(x, z) / C(x, t), T(x, z, t) / C(x, t)) for x in H}
            if len(set(profile.values())) > 1:
                drop = tuple((v * C(z, t) for v in color))
                keep.difference_update((x for x in H if profile[x] == drop))
        need(bool(keep))
        return min(keep)
    if witness:
        A, B = witness
        u = anchor(A, B)
        v = anchor(B, A)
    else:
        u, v = s
    snap('anchors')
    # Fix a diagonal gauge and use centered pairs and triples for the interior.
    w = C(u, v)
    need(w != 0)
    N = {u: (F(1), F(0), F(0)), v: (F(0), w, F(0))}
    core = []
    free = []
    for i in V:
        if i == u or i == v:
            continue
        N[i] = (C(i, v) / w, C(u, i), T(u, i, v) / w)
        (core if any(N[i]) else free).append(i)
    snap('coefficients')
    # Orient noncommuting pairs and remove all sources together, one run per layer.
    outgoing = {i: [] for i in core}
    incoming = {i: 0 for i in core}

    def ordered(i, j):
        p, _, r = N[i]
        _, q, h = N[j]
        return (p * q, r * q, p * h * w)
    for i, j in combinations(core, 2):
        ij, ji = (ordered(i, j), ordered(j, i))
        if ij == ji:
            continue
        values = (C(i, j), T(u, i, j), T(i, j, v))
        if values == ij:
            b, c = (i, j)
        else:
            need(values == ji)
            b, c = (j, i)
        outgoing[b].append(c)
        incoming[c] += 1
    todo = [i for i in core if incoming[i] == 0]
    layers = []
    while todo:
        layers.append(sorted(todo))
        nxt = []
        for i in todo:
            for j in outgoing[i]:
                incoming[j] -= 1
                if not incoming[j]:
                    nxt.append(j)
        todo = nxt
    need(sum(map(len, layers)) == len(core) and (len(layers) >= 2) == bool(witness))
    if not layers:
        layers = [[]]
    layers[0].insert(0, u)
    layers[-1].append(v)
    return pack(2, layers, free, N)
