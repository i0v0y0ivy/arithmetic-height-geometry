#!/usr/bin/env python3
"""Michael Li. Exact tests for AHG-Identities. Python 3.10+, SymPy 1.14.
Run with python3 AHG-Identities.py. No network calls.
Inputs named triples are (ramification index, residue degree, different exponent).
The first part works with finite products of maximal local orders only.
"""
from collections import Counter
from itertools import product
from math import prod
import sympy as sp

z = sp.symbols("z")
Q = sp.Rational


def poly(x):
    return sp.Poly(x, z, domain=sp.QQ)


def visible(N, triples):
    out = []
    for e, f, d in triples:
        L = N*e-d
        if L > 0:
            out.append((L, f, min(e, L)))
    return sorted(out)


def joint_from_visible(p, parts):
    """Normalized distribution of (w_N,w_{N-1}); no total rank needed."""
    mass = {(0, 0): Q(1)}
    for L, f, h in parts:
        if L < 1 or not 1 <= h <= L or f < 1:
            raise ValueError("invalid visible triple")
        new = Counter()
        for j in range(L+1):
            prob = Q(1, p**(f*(L-j))) * (1 - Q(1, p**f) if j else 1)
            for (a, u), v in mass.items():
                new[a+f*j, u+f*max(j-h, 0)] += v*prob
        mass = dict(new)
    return mass


def histogram(p, N, triples):
    """Direct finite counts by the valuation of x, independent of the inverse."""
    out = {(0, 0): 1}
    for e, f, d in triples:
        nxt = Counter()
        for k in range(N*e + 1):
            ct = 1 if k == N*e else (p**f-1)*p**(f*(N*e-k-1))
            a, u = (f*max(j*e-d-k, 0) for j in (N, N-1))
            for (a0, u0), num in out.items():
                nxt[a0+a, u0+u] += ct*num
        out = dict(nxt)
    return out


def compress(hist):
    """The only data retained per a are headcount and total increment."""
    counts, sums = Counter(), Counter()
    for (a, u), n in hist.items():
        counts[a] += n
        sums[a] += n*(a-u)
    return counts, sums


def response(p, counts, sums):
    base = z / p
    return sp.cancel(sum(sums[a]*base**a for a in counts) /
                     sum(counts[a]*base**a for a in counts))


def denominator(p, L, f):
    return poly(1 + (1-Q(1,p**f))*sum(z**(f*j) for j in range(1, L+1)))


def invert_response(p, R):
    """Return all visible (L,f,h) with multiplicity from the rational function.
    Assumes a realizable exact response; no claim to recognize all local fields.
    """
    if not sp.isprime(p):
        raise ValueError("prime required")
    P, den = map(poly, sp.fraction(sp.cancel(R)))
    if not den.nth(0) or P.nth(0):
        raise ValueError("normalization failed")
    deg = den.degree()
    out, used = [], 0
    for f in range(1, deg+1):
        for L in range(1, deg//f + 1):
            D = denominator(p, L, f)
            rest, rem = den.div(D)
            if not rem.is_zero:
                continue
            used += D.degree()
            U = (P*sp.invert(rest, D)).rem(D)
            C = U - D.mul_ground(U.nth(0))
            a = [C.nth(f*j) / (f*(1-Q(1,p**f))) for j in range(L+1)]
            a.append(a[-1])
            for h in range(1, L+1):
                n = 2*a[h]-a[h-1]-a[h+1]
                if n.is_integer is not True or n < 0:
                    raise ValueError("invalid multiplicity")
                out.extend([(L, f, h)]*int(n))
    if used != deg or sp.cancel(response(p, *compress(joint_from_visible(p, out)))-R) != 0:
        raise ValueError("response has unexplained terms")
    return sorted(out)


def recover(p, N, b, R):
    """Recover exact parameter multiset only if the uniform stopping test passes."""
    parts = invert_response(p, R)
    if sum(f*h for L, f, h in parts) != b:
        raise ValueError("uniform stopping test failed")
    return sorted((h, f, N*h-L) for L, f, h in parts)


def test_response():
    cases = [(2, [(1,1,0), (1,2,0), (2,1,2), (2,1,3), (2,1,3)]),
             (3, [(1,2,0), (2,2,1), (3,1,3), (3,1,4)]),
             (5, [(1,1,0), (2,1,1), (2,1,1), (3,2,2)]),
             (2, [(2,1,3), (4,1,9), (3,1,2)]),
             (2, [(2,1,2), (4,1,11)]),
             (2, [(2,1,3)])]
    count = 0
    for p, ts in cases:
        b = sum(e*f for e, f, d in ts)
        target = 1+max((d+e-1)//e for e, f, d in ts)
        loss = 0
        for N in range(1, target+1):
            H = histogram(p, N, ts)
            total = p**(N*b)
            assert sum(H.values()) == total
            R = response(p, *compress(H))
            parts = invert_response(p, R)
            assert parts == visible(N, ts)
            assert joint_from_visible(p, parts) == {k:Q(v, total) for k, v in H.items()}
            limit = sp.limit(R, z, sp.oo)
            assert limit == sum(f*h for L, f, h in parts)
            assert bool(limit == b) == (N == target)
            loss += b-limit
            if N == target:
                assert recover(p, N, b, R) == sorted(ts)
            count += 1
        assert loss == sum(d*f for e,f,d in ts)
    print("Rational inverse, full joint distribution and different sum:", count, "levels")


def direct_field(coeff, p=2, N=2):
    """Enumerate x,y directly via traces of powers, for the small page 5 example.
    Polynomial: X^b + sum(coeff[i]*X^i). No different exponents used.
    """
    b = len(coeff)
    A = sp.zeros(b)
    for i in range(b-1):
        A[i+1, i] = 1
    for i, a in enumerate(coeff):
        A[i, b-1] = -a
    tr = [int((A**k).trace()) for k in range(3*b-2)]
    labels = list(product(range(p**N), repeat=b))
    dist = Counter()
    for x in labels:
        B = [[sum(v*tr[i+j+k] for k, v in enumerate(x))
              for j in range(b)] for i in range(b)]
        outputs = [tuple(sum(v*w for v,w in zip(y,row)) for row in B) for y in labels]
        pair = []
        for j in (N,N-1):
            size = len({tuple(v % (p**j) for v in a) for a in outputs})
            power = 0
            while p**power < size:
                power += 1
            assert p**power == size
            pair.append(power)
        dist[tuple(pair)] += 1
    return dist


def combine(A, B):
    ans = Counter()
    for (x,y), a in A.items():
        for (v,w), b in B.items():
            ans[x+v, y+w] += a*b
    return ans


def marginal(H, i):
    ans = Counter()
    for key, n in H.items():
        ans[key[i]] += n
    return ans


def test_two_marginals():
    A = combine(direct_field([2,2,0,0]), direct_field([0]))
    B = combine(direct_field([-2,0,0]), direct_field([2,2]))
    assert A == histogram(2, 2, [(4,1,4),(1,1,0)])
    assert B == histogram(2, 2, [(3,1,2),(2,1,2)])
    assert all(marginal(A,i)==marginal(B,i) for i in (0,1))
    assert A[2,1] == 32 and B[2,1] == 0
    assert response(2,*compress(A)) != response(2,*compress(B))
    print("Independent direct enumeration:", sum(A.values()), sum(B.values()),
          "inputs. Counts in cell (2,1):", A[2,1], B[2,1])


def signature(N, ts):
    return sorted((N*e-d, f) for e,f,d in ts if N*e>d)


def rank(ts):
    return sum(e*f for e,f,d in ts)


def test_many_marginals():
    for p in (2,3,5):
        depths = (2,3,5,8)
        E = p*(1+sum(n-1 for n in depths))
        A, B = [], []
        for mask in product((0,1), repeat=len(depths)):
            e = E+p*sum(mask)
            j = 1+p*sum(bit*(n-1) for bit,n in zip(mask,depths))
            assert 1 <= j < e and j%p
            (A,B)[sum(mask)%2].append((e,1,e-1+j))
        assert rank(A) == rank(B) and sorted(A) != sorted(B)
        assert all(signature(n,A) == signature(n,B) for n in (1,*depths))
        assert visible(3,A) != visible(3,B)
    print("Separate histogram signatures agree at depths 1,2,3,5,8 for p=2,3,5")


def valuation(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def choices(e, p):
    """All j=d-e+1 via the valuations of the Eisenstein derivative terms."""
    cap = e*valuation(e, p)
    opts = {cap}
    for i in range(1,e):
        opts.update(range(i+e*valuation(i,p), cap, e))
    return sorted(opts)


def rank_partitions(p, b):
    items = [(e,f,e-1+j) for e in range(1,b+1)
             for f in range(1,b//e+1) for j in choices(e,p)]

    def rec(left, start):
        if not left:
            yield ()
            return
        for k in range(start,len(items)):
            e,f,d = items[k]
            if e*f <= left:
                for rest in rec(left-e*f,k):
                    yield ((e,f,d),)+rest
    return list(rec(b,0))


def check_small():
    cases = rank_partitions(2,9)
    counts = []
    for N in range(1,26):
        c = Counter(tuple(signature(N, ts)) for ts in cases)
        counts.append(sum(n*(n-1)//2 for n in c.values()))
    assert len(cases)==426
    assert counts[:8]==[13037,739,83,7,0,1,1,0] and not any(counts[7:])
    print("p=2 rank 9, 426 multisets. Equal-signature pairs N=1..8:", counts[:8])


def check_spectrum(p):
    """Check the proof with finite lists of ambiguous component types."""
    b = 7*p-1
    assert p>=7 and sp.isprime(p) and b<p*p
    for m in range(b+1):
        N = m+1
        if m == 2*p or m >= 3*p:
            # For m>b all lengths are automatically separated between e's.
            bylength = {}
            for e in range(1,b+1):
                for j in choices(e,p):
                    L = 1+m*e-j
                    assert L>0
                    bylength.setdefault(L,[]).append(e)
            for L, vals in bylength.items():
                if len(vals)>1:
                    assert len(vals)==2
                    small, large = vals
                    if m in (2*p,3*p):
                        k = large-small
                        assert large==m*k and small==(m-1)*k and b//(m-1)<=3
                    else:
                        assert small>=4*p-2 and 2*small>b
            continue
        if m==0:
            A, B = [(p,1,p)], [(p,1,p+1)]
        elif m==p:
            A = [(p,1,2*p-1)]*2 + [(p-1,2,p-2)]
            B = [(p-1,1,p-2)]*2 + [(p,2,2*p-1)]
        else:
            assert 1<=m<3*p and m%p
            A = [(3*p,1,3*p-1+m), (4*p-1,1,4*p-2)]
            B = [(3*p-1,1,3*p-2), (4*p,1,4*p-1+m)]
        for ts in (A,B):
            ts.extend([(1,1,0)]*(b-rank(ts)))
            assert rank(ts)==b and all(d-e+1 in choices(e,p) for e,f,d in ts)
        assert signature(N,A)==signature(N,B) and sorted(A)!=sorted(B)
    print(f"p={p}, b={b}: verified ambiguity bounds and failure witnesses; "
          f"depth set {{{2*p+1}}} union [{3*p+1},infinity)")


def min_index_four(G):
    """Exact index for a nonsingular symmetric integral Gram matrix."""
    from sympy.matrices.normalforms import smith_normal_form
    G = sp.Matrix(G)
    if not G.is_symmetric() or not G.det() or not all(x.is_Integer for x in G):
        raise ValueError("symmetric nonsingular integer matrix required")
    b = G.rows
    d = abs(smith_normal_form(G,domain=sp.ZZ)[-1,-1])
    return (d**b // abs(G.det()))**(2*b**3)


def check_tensor_four():
    G = sp.diag(1,3)
    gram = sp.kronecker_product(G,G,G,G)
    cases = sorted(range(16), key=lambda i: int(gram[i,i]))
    gram = gram.extract(cases,cases)
    # Columns 1 and 2 mod 3 are (1,0,1,-1), (0,1,1,1).
    H = sp.Matrix([[1,0,0,0],[0,1,0,0],[1,1,3,0],[-1,1,0,3]])
    P = sp.diag(9,3*H,3*sp.eye(6),H,1)
    normal = P.T*gram*P/81
    assert abs(P.det()) == min_index_four(G) == 3**16
    assert all(a.is_Integer for a in normal) and normal.det()==1
    print("Fourth tensor power: scale 81, index",abs(P.det()),"normalized det",normal.det())


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O so all exact checks run.")
    test_response()
    test_two_marginals()
    test_many_marginals()
    check_small()
    for p in (7,11,13,17,19):
        check_spectrum(p)
    check_tensor_four()
    print("All exact checks passed.")
