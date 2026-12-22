"""AHG-Lift. Python 3.10+, standard library only.

The recovery routines see labels and callbacks. Coordinates are used only by
the synthetic test oracles and in assertions against known ground truth.
All opportunities to search over infinite data must be supplied as finite
witness sets for these tests. Finite tests do not certify infinite inputs.
"""
from fractions import Fraction as Fr
from functools import lru_cache
from itertools import combinations, product
from math import gcd, lcm
from random import Random


def unique(values):
    values = iter(values)
    try:
        first = next(values)
    except StopIteration as exc:
        raise ValueError("missing witness") from exc
    if any(v != first for v in values):
        raise ValueError("ambiguous witness")
    return first


def comparison_adder(labels, contexts, equal, zero, auxiliaries=None):
    """Return an adder for rank >=2 from same-context equality E(x,y,c).
    The supplied contexts must separate relevant nonparallel differences.
    The search set must contain intermediate and final answers. No input to
    equal involves adding or subtracting labels.
    """
    labels, contexts = tuple(labels), tuple(contexts)
    axes = labels if auxiliaries is None else tuple(auxiliaries)

    @lru_cache(None)
    def direction(x, y):
        return tuple(i for i, c in enumerate(contexts) if equal(x, y, c))

    def independent(x, y):
        return x != zero and y != zero and direction(x, zero) != direction(y, zero)

    @lru_cache(None)
    def corner(x, y):
        if not independent(x, y):
            raise ValueError("dependent edges")
        return unique(w for w in labels
                      if direction(w,x)==direction(y,zero)
                      and direction(w,y)==direction(x,zero))

    def add(x, y):
        if x == zero or y == zero:
            return y if x == zero else x
        if independent(x, y):
            return corner(x, y)
        z = next((t for t in axes if independent(x,t)), None)
        if z is None:
            raise ValueError("no independent auxiliary")
        c = corner(corner(x, z), y)
        if c == z:
            return zero
        # Invert P(w,z)=c by imposing its two incidence conditions directly.
        return unique(w for w in labels if independent(w,z)
                      and direction(c,w)==direction(z,zero)
                      and direction(c,z)==direction(w,zero))
    return add


def dot(a, b):
    return sum(x*y for x,y in zip(a,b))


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(Fr, row))
        for i, w in pivots.items():
            if v[i]:
                v = [x-v[i]*y for x,y in zip(v, w)]
        if any(v):
            i = next(j for j,a in enumerate(v) if a)
            pivots[i] = [x/v[i] for x in v]
    return len(pivots)


def canonical(v):
    v = tuple(v)
    return tuple(-x for x in v) if next((x for x in v if x),0)<0 else v


def calibrate(axes, probes, extra, witnesses, magnitude):
    """Reconstruct a full spark (2b-1)-row frame in rational axis coordinates.
    Inputs are labels, fixed context tags, and a callback for magnitudes.
    """
    b = len(axes)
    if b<1 or len(probes)!=b or len(extra)!=b-1:
        raise ValueError("wrong frame size")
    d = [magnitude(x,c) for x,c in zip(axes,probes)]
    if not all(d) or any(magnitude(x,c) for i,x in enumerate(axes)
                         for j,c in enumerate(probes) if i!=j):
        raise ValueError("axis pattern")
    def lengths(x):
        return tuple(Fr(magnitude(x,c),a) for c,a in zip(probes,d))
    mixed = []
    for i in range(1,b):
        g = extra[0]
        want = tuple(int(j in (0,i)) for j in range(b))
        w = next((x for x in witnesses if lengths(x)==want
                  and magnitude(x,g)==magnitude(axes[0],g)+magnitude(axes[i],g)),None)
        if w is None:
            raise ValueError("missing mixed witness")
        mixed.append(w)
    measurements = []
    for g in extra:
        a = magnitude(axes[0],g)
        if a==0:
            raise ValueError("invisible axis")
        row = [Fr(a)]
        for x,w in zip(axes[1:],mixed):
            h=magnitude(x,g)
            val = Fr(magnitude(w,g)**2-a*a-h*h, 2*a)
            if abs(val)!=h:
                raise ValueError("inconsistent measurements")
            row.append(val)
        measurements.append(tuple(row))
    diag=[tuple(d[i] if i==j else 0 for j in range(b)) for i in range(b)]
    if any(rank(rows)!=b for rows in combinations(diag+measurements,b)):
        raise ValueError("frame not full spark")

    def decode(x):
        data=lengths(x)
        obs=[magnitude(x,g) for g in extra]
        def possible():
            for z in product(*[(a,-a) if a else (a,) for a in data]):
                if all(abs(dot(row,z))==a for row,a in zip(measurements,obs)):
                    yield canonical(z)
        return unique(possible())
    return decode


def adaptive(b, measure):
    """measure(h) returns the magnitude of the integer row h on a hidden
    vector of integer readings. Assumes composite probes are available.
    """
    if b < 1:
        raise ValueError("rank must be positive")
    out=[0]*b
    j=None
    for i in range(b):
        h=[0]*b
        if j is None:
            h[i]=1
            a=measure(tuple(h))
            if a:
                j=i
                out[i]=a
        else:
            m=2*a+1
            h[j],h[i]=1,m
            y=measure(tuple(h))
            z=unique(t for t in (y,-y) if t%m==a)
            out[i]=(z-a)//m
    return tuple(out)


def align_pair(x,y,ux,uy,contexts,modulus,magnitude,lookup_pair,repeat,compare):
    """Return +1 if decoded representatives have the correct relative sign.
    x,y are primitive labels in distinct directions. lookup_pair(u) returns
    any label decoded as {u,-u}. Uses a single modular comparison on success.
    """
    if modulus<2:
        raise ValueError("invalid modulus")
    for c in contexts:
        a,d=magnitude(x,c),magnitude(y,c)
        h=lcm(a,d)
        if 2*h % modulus == 0:
            continue
        w=lookup_pair(tuple(u+v for u,v in zip(ux,uy)))
        t=magnitude(w,c)
        if t not in (a+d,abs(a-d)):
            raise ValueError("bad representatives")
        actual=compare(repeat(h//a,x),repeat(h//d,y),c,modulus)
        return 1 if actual==(t==a+d) else -1
    raise ValueError("no separating context in the supplied search set")


def pivot_rows(rows, ncols):
    """Exact reduced rows, indexed by pivot. Fail on ragged data."""
    piv={}
    for row in rows:
        v=list(map(Fr,row))
        if len(v)!=ncols:
            raise ValueError("row shape")
        for i,w in piv.items():
            if v[i]:
                v=[x-v[i]*y for x,y in zip(v,w)]
        if not any(v):
            continue
        j=next(i for i,a in enumerate(v) if a)
        v=[a/v[j] for a in v]
        for i,w in list(piv.items()):
            if w[j]:
                piv[i]=[x-w[j]*y for x,y in zip(w,v)]
        piv[j]=v
    return piv


def primitive_form(labels, zero, equal, degree):
    """Use only known zero tuples in a finite labelled coordinate sample.
    labels maps reconstructed integral coordinate tuples to opaque names.
    equal(x,y,c) compares the outputs, where c is a tuple of labels.
    """
    b=len(next(iter(labels)))
    terms=list(product(range(b),repeat=degree))
    idx=sorted(set(tuple(sorted(t)) for t in terms))
    pos={t:i for i,t in enumerate(idx)}
    def rows():
        for vs in product(labels,repeat=degree):
            if equal(labels[vs[0]],zero,tuple(labels[v] for v in vs[1:])):
                row=[0]*len(idx)
                for t in terms:
                    coeff=1
                    for v,i in zip(vs,t):
                        coeff*=v[i]
                    row[pos[tuple(sorted(t))]]+=coeff
                yield row
    piv=pivot_rows(rows(),len(idx))
    if len(piv)!=len(idx)-1:
        raise ValueError("zero tuples do not determine a line")
    j=next(i for i in range(len(idx)) if i not in piv)
    v=[Fr(1) if i==j else -piv[i][j] for i in range(len(idx))]
    d=lcm(*(x.denominator for x in v))
    out=tuple(int(x*d) for x in v)
    return dict(zip(idx,canonical(tuple(x//gcd(*out) for x in out))))


def rational_solve(A,y):
    n=len(A[0])
    piv=pivot_rows((list(row)+[t] for row,t in zip(A,y)),n+1)
    if set(piv)!=set(range(n)):
        raise ValueError("no unique solution")
    return tuple(piv[i][-1] for i in range(n))


def matmul(A,B):
    return tuple(tuple(dot(row,col) for col in zip(*B)) for row in A)


def integral(v):
    if any(Fr(x).denominator!=1 for x in v):
        raise ValueError("nonintegral coordinates")
    return tuple(map(int,v))


def product_from_equalities(labels, zero, equal):
    """Recover a signed product, its unit, and its trace pairing.
    Assumes coordinates are in a genuine integral basis. The two observed
    tensors must be determined by the sampled zero tuples. This function
    checks the reconstructed algebra, not the unseen infinite data.
    """
    b=len(next(iter(labels)))
    F=primitive_form(labels,zero,equal,2)
    G=primitive_form(labels,zero,equal,3)
    def at(T,*indices):
        return T[tuple(sorted(indices))]
    R=range(b)
    B=[[at(F,i,j) for j in R] for i in R]
    cols={(i,j):integral(rational_solve(B,[at(G,i,j,k) for k in R]))
          for i in R for j in R}
    L=[tuple(tuple(cols[i,j][k] for j in R) for k in R) for i in R]
    if any(matmul(x,y)!=matmul(y,x) for x,y in combinations(L,2)):
        raise ValueError("nonassociative product")
    U=[[M[i][j] for M in L] for i in R for j in R]
    e=integral(rational_solve(U,[int(i==j) for i in R for j in R]))
    def trace(M):
        return sum(M[i][i] for i in R)
    H=tuple(tuple(trace(matmul(x,y)) for y in L) for x in L)
    if rank(H)!=b:
        raise ValueError("singular trace pairing")
    content=gcd(*(trace(M) for M in L))
    for T in (F,G):
        values=[]
        for idx in T:
            M=L[idx[0]]
            for j in idx[1:]:
                M=matmul(M,L[j])
            values.append(trace(M))
        if canonical(values)!=tuple(content*c for c in T.values()):
            raise ValueError("not primitive ordinary trace tensors")
    return e,L,H


def grid(radius, b=2):
    return list(product(range(-radius,radius+1),repeat=b))


def opaque():
    rng=Random(17)
    names,coords={},{}
    def tag(v):
        v=tuple(map(Fr,v))
        if v not in names:
            name=f"L{rng.getrandbits(96):024x}"
            assert name not in coords
            names[v],coords[name]=name,v
        return names[v]
    return tag,coords


def demo_geometry():
    tag,coords=opaque()
    points=list(map(tag,grid(5)))
    # The 121 candidate labels have pair differences in [-10,10]^2.
    # Each possible nonzero difference (a,b) has testing normal (2b,-a).
    # The decoder only sees the resulting finite list of opaque tags.
    def normalize(v):
        d=gcd(*v)
        return canonical(tuple(a//d for a in v))
    contexts=[tag(z) for z in sorted({normalize((2*b,-a)) for a,b in grid(10) if a or b})]
    # Precompute signed values on the oracle side, never expose them.
    nx=tuple(map(tag,grid(2)))
    zero=tag((0,0))
    def read(x,c):
        a,b=coords[x]
        s,t=coords[c]
        return int(2*a*s+4*b*t)
    anchor=[tag((1,0)),tag((0,1))]
    observed=contexts+points
    table={c:{x:read(x,c) for x in points} for c in observed}
    def equal(x,y,c):
        return table[c][x]==table[c][y]
    o=unique(c for c in points if all(equal(u,points[0],c) for u in points))
    assert o==zero
    add=comparison_adder(points,contexts,equal,o,anchor)
    for x,y in product(nx,repeat=2):
        z=add(x,y)
        assert coords[z]==tuple(a+b for a,b in zip(coords[x],coords[y]))
    print("same-context equality:",len(nx)**2,"sums,",len(contexts),"test contexts")
    # Recover multiplication with only same-context equality queries. Do not
    # pass numeric traces or a unit label to the reconstruction.
    basis=[tag((1,1)),tag((0,1))]
    neg=[unique(t for t in map(tag,grid(1)) if add(t,x)==o) for x in basis]
    def multiples(x,y):
        return {0:o,1:x,-1:y,2:add(x,x),-2:add(y,y)}
    m0,m1=[multiples(x,y) for x,y in zip(basis,neg)]
    sample={(a,b):add(m0[a],m1[b]) for a,b in grid(2)}
    def equal23(x,y,tail):
        assert y==o
        a,b=map(int,coords[x])
        for t in tail:
            s,u=map(int,coords[t])
            a,b=a*s+2*b*u,a*u+b*s
        return a==0
    e,L,H=product_from_equalities(sample,o,equal23)
    assert e==(1,-1) and H==((6,4),(4,4))
    assert L==[((3,2),(-1,-1)),((2,2),(-1,-2))]
    print("two equality tables: hidden unit",e,"trace matrix",H,"disc",H[0][0]*H[1][1]-H[1][0]**2)
    # A failure example for modulus 8, including all binary residues on the grid.
    def flip(x):
        a,b=coords[x]
        return tag((a,-b)) if not a else x
    assert all((read(x,y)-read(flip(x),flip(y)))%8==0 for x,y in product(nx,repeat=2))
    assert flip(add(flip(anchor[0]),flip(anchor[1])))!=add(*anchor)
    print("mod 8 counterexample:",len(nx)**2,"identical residues; sums differ")
    tests=[tag((1,0)),tag((0,1)),tag((1,1))]
    mag=lambda x,c: abs(read(x,c))
    H=[[mag(x,c)**2 for c in tests] for x in tests]
    assert rank(H)==3
    decode=calibrate(anchor,anchor,[tests[-1]],points,mag)
    pool={decode(x):x for x in points}
    assert all(decode(x)==canonical(coords[x]) for x in points)
    directions=sorted({canonical(v) for v in grid(2) if gcd(*v)==1})
    data=[tag(tuple((-1)**(i%2)*t for t in v)) for i,v in enumerate(directions)]
    D=max(gcd(*(mag(x,c) for c in anchor)) for x in data)
    assert D==4
    def repeat(k,x):
        return tag([k*t for t in coords[x]])
    def choose(v):
        return pool[canonical(v)]
    valid=[]
    for M in range(2,33):
        counter=[0]
        def compare(x,y,c,m):
            counter[0]+=1
            return (read(x,c)-read(y,c))%m==0
        x=data[0]
        passed=True
        for y in data[1:]:
            try:
                rel=align_pair(x,y,decode(x),decode(y),points,M,mag,choose,repeat,compare)
            except ValueError as exc:
                if not str(exc).startswith("no separating"):
                    raise
                passed=False
                break
            assert rel==(1 if (coords[x]==decode(x))==(coords[y]==decode(y)) else -1)
        assert passed==(2*D%M!=0)
        if passed:
            assert counter[0]==len(data)-1
            valid.append(M)
    print("D",D,"directions",len(data),"comparisons",len(data)-1,
          "insufficient moduli in 2..32:", sorted(set(range(2,33))-set(valid)))


def demo_rank_three():
    # Ordinary trace on Z^3 with coordinatewise multiplication.
    tag,coords=opaque()
    axes=[tag((1,0,0)),tag((0,1,0)),tag((0,0,1))]
    extra=[tag((1,-2,3)),tag((3,1,-2))]
    pts=list(map(tag,grid(2,3)))
    mag=lambda x,c:abs(int(dot(coords[x],coords[c])))
    get=calibrate(axes,axes,extra,pts,mag)
    for x in pts:
        a,b,c=coords[x]
        assert get(x)==canonical((a,-b,c))
    tests=grid(3,3)
    for v in tests:
        calls=[0]
        def read(h):
            calls[0]+=1
            return abs(dot(v,h))
        assert adaptive(3,read)==canonical(v)
        assert calls[0]==3
    print("rank 3: fixed frame",len(pts),"vectors; adaptive",len(tests),"vectors, 3 queries each")


if __name__=="__main__":
    demo_geometry()
    demo_rank_three()
