"""Count optimal orders with identity off matrices, alongside ordinary orders.

From this directory run python3 -B normalized.py. No external packages.
The wrapper processes the output of recover() with no additional queries.
"""
from itertools import combinations, permutations, product
from math import factorial, prod

from recover import recover


def recover_both(n, ask, seed_order=None):
    """Return recover's result with N_I and the eligible endpoint pair count t.

    count is the ordinary number of optimal orders. N_I counts those that
    admit the same minimum width with every off matrix equal to identity.
    t counts unordered core endpoint pairs, with the two orientations counted
    separately by the factor two in N_I. At width one no endpoints are needed.
    """
    ans = recover(n, ask, seed_order)
    if ans['width'] == 1:
        ans.update(N_I=ans['count'], t=None)
        return ans
    blocks = ans['blocks']
    m = n - len(ans['free'])
    insert = factorial(n) // factorial(m)
    if len(blocks) == 1:
        # Includes the case of two endpoints and no interior label.
        pairs = combinations(blocks[0], 2)
        rem = factorial(m - 2)
    else:
        pairs = product(blocks[0], blocks[-1])
        rem = (factorial(len(blocks[0]) - 1) * factorial(len(blocks[-1]) - 1)
               * prod(factorial(len(b)) for b in blocks[1:-1]))
    # The pairs have the order of the recovered identity-off representation.
    # C_ij=p_i*q_j there. Its two factors are unchanged by centering.
    on = ans['on']
    t = sum(on[i][1] != 0 and on[j][2] != 0 for i, j in pairs)
    ans.update(t=t, N_I=2 * insert * t * rem)
    return ans


def check_small():
    from audit import calc
    V = (1, 2, 3, 4)
    U, D, R = (0, 1, 0, 0), (0, 0, 0, 1), (0, 0, 1, 0)
    M = dict(zip(V, (U, D, U, R)))
    z = recover_both(4, lambda S: calc(V, M, S))
    assert (z['count'], z['N_I'], z['t']) == (8, 2, 1)
    print('L,D,U,R: ordinary 8, identity-off 2')
    z = recover_both(4, lambda S: -3 * 2 ** len(S))
    assert (z['width'], z['count'], z['N_I']) == (1, 24, 24)
    print('Rank one, nonunit scale: ordinary 24, identity-off 24')


def check_four():
    # Independently generate all attainable tables under one fixed order,
    # using centered triples in {0,1}^3. Test membership after each relabeling.
    # This finite image test concerns the binary centered alphabet only.
    def table(mats):
        out = []
        for mask in range(16):
            a, b = 1, 0
            for j, (p, q, r) in enumerate(mats):
                if mask >> j & 1:
                    a, b = b * q, a * p + b * r
            out.append(a)
        return tuple(out)

    rows = [table(M) for M in product(product(range(2), repeat=3), repeat=4)]
    image = set(rows)
    maps = {p: [sum(1 << (i-1) for j, i in enumerate(p) if mask >> j & 1)
                for mask in range(16)] for p in permutations(range(1, 5))}
    good = lost = bad = 0
    for y in rows:
        def val(S):
            return y[sum(1 << (i-1) for i in S)]
        z = recover_both(4, val)
        groups = {v: g for g, block in enumerate(z['blocks']) for v in block}
        total = 0
        for order, ix in maps.items():
            seen = tuple(y[i] for i in ix) in image
            core = [v for v in order if v in groups]
            sig = [groups[v] for v in core]
            ordinary = sig == sorted(sig) or sig[::-1] == sorted(sig)
            compatible = not core or val((core[0], core[-1])) != 0
            assert seen == (ordinary and compatible)
            total += seen
            good += seen
            lost += ordinary and not seen
            bad += not ordinary
        assert total == z['N_I']
    assert (good, lost, bad) == (76736, 10816, 10752)
    print('Four labels:', len(rows), 'chains,', len(image), 'tables,',
          good + lost + bad, 'chain-order pairs')
    print('Both counts include', good, 'pairs, ordinary only', lost,
          'pairs, neither', bad, 'pairs')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable Python assertions')
    check_small()
    check_four()
    print('All identity-off checks passed.')
