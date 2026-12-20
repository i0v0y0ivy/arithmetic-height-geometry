#!/usr/bin/env python3
"""Exact checks and decision routines for the bounded moment and pairing results.
Python >=3.10, SymPy >=1.12, mpmath. Run without -O.
All symbolic decision routines below are intended for rational input.
The weighted Hermite routine is for small numbers of ordered nodes.
"""
import itertools as it
from collections import Counter
from math import factorial, gcd
import sympy as s
from sympy.matrices.normalforms import smith_normal_form
from mpmath import mp

def runs(x):
    return [(a,len(list(q))) for a,q in it.groupby(x)]

def threshold(x,L=0,R=1):
    """x is an ordered tuple with one slot for each fixed positive weight."""
    assert L<R and tuple(sorted(x))==tuple(x) and x and L<=x[0]<=x[-1]<=R
    e=b=u=o=0
    prev=None
    for a,r in runs(x):
        if a in (L,R) or r>=2:
            if prev is not None: o+=(u-prev)%2
            prev=u
            if a in (L,R): e+=1
            else: b+=1
        else: u+=1
    return e+2*b+u-o

def last_signs(x,L=0,R=1):
    """All possible (alternating length, last sign), by finite-state recursion."""
    old={(0,0)}
    for a,b in runs(x):
        choices=[()]
        if a==L: choices+=[(1,)]
        elif a==R: choices+=[(-1,)]
        else:
            choices+=[(-1,),(1,)]
            if b>=2: choices+=[(-1,1)]
        new=set()
        for j,h in old:
            new.add((j,h))
            for w in choices:
                if w and w[0]!=h: new.add((j+len(w),w[-1]))
        old=new
    return old

def pows(x,n,weights=None):
    w=weights if weights is not None else [1]*len(x)
    return tuple(sum(b*a**j for a,b in zip(x,w)) for j in range(1,n+1))

def signature(M):
    """Exact Descartes sign variations, since a real symmetric matrix has real spectrum."""
    assert M==M.T
    coef=M.charpoly().all_coeffs()
    def var(neg):
        a=[s.sign(c)*(-1)**(neg*j) for j,c in enumerate(coef) if c]
        return sum(x!=y for x,y in zip(a,a[1:]))
    return var(0)-var(1)

def ordered_count(weights,values,L=-1,R=1,strict=False):
    """Number of ordered real solutions of the weighted moment equations (0 or 1).
    At least len(weights) consecutive moments are required. Extra ones are checked.
    strict=True requires all nodes distinct and interior.
    """
    w=tuple(map(s.Rational,weights)); vals=tuple(map(s.Rational,values))
    r=len(w)
    assert len(vals)>=r and all(b>0 for b in w)
    if r==0: return int(not any(vals))
    u=s.symbols('u0:'+str(r))
    equations=[p-a for p,a in zip(pows(u,len(vals),w),vals)]
    gb=s.groebner(equations[:r],*u,order='grevlex',domain=s.QQ)
    lm=[p.LM(order=gb.order).exponents for p in gb.polys]
    mon=[]
    for t in range(r*(r-1)//2+1):
        for ex in it.product(range(t+1),repeat=r):
            if sum(ex)!=t or any(all(x>=y for x,y in zip(ex,g)) for g in lm): continue
            mon.append(s.prod(a**b for a,b in zip(u,ex)))
    N=len(mon); assert N==factorial(r)
    def multiplication(f):
        columns=[]
        for b in mon:
            red=s.Poly(gb.reduce(s.expand(f*b))[1],*u)
            columns.append([red.coeff_monomial(m) for m in mon])
        return s.Matrix(columns).T
    basis=[multiplication(b) for b in mon]
    gaps=[u[0]-L]+[b-a for a,b in zip(u,u[1:])]+[R-u[-1]]
    I=s.eye(N)
    def weighted_form(G):
        return s.Matrix(N,N,lambda i,j:(G*basis[i]*basis[j]).trace())
    # Form H(1) once. H(G)=H(1) M_G.
    H=weighted_form(I)
    tests=[]
    for g in gaps:
        A=multiplication(g)
        tests.append([(s.S.Half,A),(s.S.Half,A*A)] if strict
                     else [(1,I),(s.S.Half,A),(-s.S.Half,A*A)])
    if len(vals)>r:
        d=multiplication(sum(e**2 for e in equations[r:]))
        tests.append([(1,I),(-1,d*d)])
    total=0
    for row in it.product(*tests):
        factor=1; M=I
        for c,P in row:
            factor*=c; M=M*P
        if not M.is_zero_matrix: total+=factor*signature(H*M)
    assert total in (0,1)
    return int(total)

def identify(n,values,L=0,R=1):
    """On a feasible prefix, decide uniqueness without knowing the multiset.
    Return endpoint counts, interior multiplicities if unique. None means
    nonunique OR infeasible; feasibility is assumed as in the theorem.
    """
    d=len(values)
    for left in range(n+1):
        for right in range(n-left+1):
            m=n-left-right
            vals=[p-left*L**j-right*R**j for j,p in enumerate(values,1)]
            for k in range(min(m,d)+1):
                if k==0 and m: continue
                for cuts in it.combinations(range(1,m),max(0,k-1)):
                    w=tuple(b-a for a,b in zip((0,)+cuts,cuts+(m,))) if k else ()
                    dummy=[0]*left+[j+1 for j,b in enumerate(w) for _ in range(b)]+[k+1]*right
                    if threshold(dummy,0,k+1)>d: continue
                    if ordered_count(w,vals,L,R,strict=True): return (left,w,right)
    return None

def recognize(G):
    """Exact finite regular-pair test, no supplied period, parameter or ordering."""
    G=s.Matrix(G); m=G.rows
    if m<2 or G.cols!=m or G!=G.T: return None
    if any(G[i,i]!=1 for i in range(m)): return None
    pairs=list(it.combinations(range(m),2))
    if any(not 0<G[i,j]<1 for i,j in pairs): return None
    h=max(G[i,j] for i,j in pairs)
    if m==2: return 1-h*h
    edges=[(i,j) for i,j in pairs if G[i,j]==h]
    if len(edges)!=m: return None
    for i in range(m):
        js=[j for j in range(m) if j!=i and G[i,j]==h]
        if len(js)>=2: break
    z=G[js[0],js[1]]
    den=1+z-2*h*h
    if den<=0: return None
    t=(1+z)*(1-h*h)**2/den
    if not 0<t<1: return None
    g=G[:,i]; E=s.diag(*[1-a*a for a in g])
    B=t*(G-g*g.T)-E*G*E
    if any(B[j,j]<0 for j in range(m)) or B.rank()>1: return None
    return t

def poly(x,z):
    return s.Poly(s.prod(z-a for a in x),z)

def companion(f):
    n=f.degree()
    A=s.zeros(n)
    for i in range(n-1): A[i+1,i]=1
    for i in range(n): A[i,-1]=-f.nth(i)
    return A

def smith(A):
    S=smith_normal_form(A,domain=s.ZZ)
    return [abs(int(S[i,i])) for i in range(min(A.shape))]

def local(P):
    z=P.gen; D=P.sqf_part().monic(); r=D.degree(); n=P.degree()
    C=companion(P)
    mats=[s.eye(n)]
    for j in range(max(2*r,n)): mats.append(mats[-1]*C)
    H=s.Matrix(r,r,lambda i,j:mats[i+j].trace())
    B=sum((P.diff().nth(j)*mats[j] for j in range(n)),s.zeros(n))
    hs,bs=smith(H),smith(B)
    assert bs==hs+[0]*(n-r)
    assert H.det()==D.discriminant()*s.prod(e**f.degree() for f,e in P.sqf_list()[1])
    return hs,bs

def exact_order_sums(levels):
    """Möbius inversion for equal-length, divisor-closed moment prefixes.

    Input keys are positive integers. Each row starts with the point count.
    The caller supplies consistent data. This transform alone does not
    certify representability by real samples or a system of reflections.
    """
    if not levels or any(type(m) is not int or m<=0 for m in levels):
        raise ValueError("expected positive integer levels")
    width=len(next(iter(levels.values())))
    if not width or any(len(row)!=width for row in levels.values()):
        raise ValueError("expected a common prefix including moment zero")
    out={}
    for m in sorted(levels):
        divs=s.divisors(m)
        if any(c not in levels for c in divs):
            raise ValueError("missing divisor of level %d" % m)
        out[m]=tuple(sum(s.mobius(m//c)*levels[c][j] for c in divs)
                     for j in range(width))
    return out

def six_point_check():
    # Point j in Z/6Z has reading (j+1)/7. Keep only moments 0, 1, 2.
    x=[s.Rational(j+1,7) for j in range(6)]
    rows={}
    for m in (1,2,3,6):
        vals=[v for j,v in enumerate(x) if m*j%6==0]
        rows[m]=(len(vals),)+pows(vals,2)
    pieces=exact_order_sums(rows)
    z=s.Symbol('z')
    whole=s.S.One
    for d,(n,p1,p2) in pieces.items():
        assert n in (1,2)
        part=z-p1 if n==1 else z*z-p1*z+(p1*p1-p2)/2
        block=[v for j,v in enumerate(x) if 6//gcd(j,6)==d]
        assert s.expand(part-poly(block,z).as_expr())==0
        whole*=part
    assert s.expand(whole-poly(x,z).as_expr())==0
    assert threshold(x)==6 and max(int(v[0]) for v in pieces.values())==2
    print("Six distinct readings from layers 1, 2, 3, 6: exact recovery at order 2")


def reflection_checks():
    # Includes the noncommutative group S3 with r_x(y)=x y^(-1) x.
    from functools import lru_cache
    S=list(it.permutations(range(3)))
    def compose(x,y): return tuple(x[j] for j in y)
    def flip(i,j):
        a,b=S[i],S[j]
        return S.index(compose(a,compose(tuple(b.index(k) for k in range(3)),a)))
    for R in [[[(2*i-j)%6 for j in range(6)] for i in range(6)],
              [[flip(i,j) for j in range(6)] for i in range(6)]]:
        X=range(6)
        for x,y,z in it.product(X,repeat=3):
            assert R[x][x]==x and R[x][R[x][y]]==y
            assert R[x][R[y][R[x][z]]]==R[R[x][y]][z]
        @lru_cache(None)
        def mul(n,x):
            if n<0: return R[0][mul(-n,x)]
            y=x if n%2 else 0
            for _ in range(n//2): y=R[x][R[0][y]]
            return y
        for x in X:
            for i,j in it.product(range(-8,9),repeat=2):
                assert mul(i,mul(j,x))==mul(i*j,x)
                assert R[mul(i,x)][mul(j,x)]==mul(2*i-j,x)
        d=[next(i for i in range(1,7) if mul(i,x)==0) for x in X]
        D=[1,2,3,6]
        K={i:{x for x in X if mul(i,x)==0} for i in D}
        for i,j in it.product(D,repeat=2):
            assert K[i]&K[j]==K[gcd(i,j)]
            assert {x for x in X if mul(j,x) in K[i]}=={x for x in X if mul(i*j,x)==0}
        for f in it.product(range(3),repeat=6):
            chain=all(f[x]!=f[y] or d[x]%d[y]==0 or d[y]%d[x]==0 for x,y in it.combinations(X,2))
            def counts(A): return Counter(f[x] for x in A)
            Q={i:counts(K[i]) for i in D}
            lossless=True
            for i,j in it.combinations(D,2):
                g=gcd(i,j)
                extra=counts(K[i]-K[g]) & counts(K[j]-K[g])
                assert Q[i]&Q[j]==Q[g]+extra
                if extra: lossless=False
            assert lossless==chain
            for m in D:
                for j in range(3):
                    a=sum(s.mobius(m//c)*sum(f[x]**j for x in K[c]) for c in D if m%c==0)
                    assert a==sum(f[x]**j for x in X if d[x]==m)
    print("Reflections on C6 and S3; collision and inversion tests: 1458 assignments")


def tests():
    six_point_check()
    reflection_checks()
    cnt=0
    for n in range(1,9):
        for x in it.combinations_with_replacement(range(6),n):
            S=last_signs(x,0,5)
            k=threshold(x,0,5)
            assert k==max(j for j,h in S)
            assert k==n or sum(j==k for j,h in S)==1
            cnt+=1
    print('Alternating-word vs closed threshold:',cnt,'patterns')
    tests=0
    directions=0
    for n in range(2,7):
        for weights in [list(range(1,n+1)),[1]*n]:
            for d in range(1,n+1):
                groups={}
                for x in it.combinations_with_replacement(range(6),n):
                    v=pows(x,d,weights)
                    key=v[:-1]
                    if key not in groups: groups[key]=[[],[]]
                    groups[key][0].append(v[-1]); groups[key][1].append(x)
                for vals,xs in groups.values():
                    lo=min(vals); hi=max(vals)
                    for v,x in zip(vals,xs):
                        S=last_signs(x,0,5)
                        if v<hi:
                            assert (d,1) in S
                            directions+=1
                        if v>lo:
                            assert (d,-1) in S
                            directions+=1
                        tests+=1
    assert (tests,directions)==(9492,7177)
    print('Grid cases:',tests,'feasible directions checked:',directions)
    a=[0,s.S.Half,s.S.Half,1]
    b=[s.Rational(i,10) for i in (1,2,8,9)]
    assert pows(a,3)==pows(b,3) and pows(a,4)!=pows(b,4)
    assert threshold(a)==4
    assert identify(3,[s.Rational(3,2),s.Rational(5,4)])==(1,(1,),1)
    assert identify(4,pows(a,3)) is None
    print('Third moments coincide, fourth moments:',pows(a,4)[-1],pows(b,4)[-1])
    for w,x in [((1,2,3),(-1,0,1)),((2,2,2),(0,0,0)),
                ((3,2,1),(-1,-1,s.S.Half)),((1,1,1),(-1,0,1)),
                ((2,1,4),(-s.S.Half,s.Rational(1,3),s.Rational(2,3)))]:
        a=pows(x,4,w)
        assert ordered_count(w,a)==1
        assert ordered_count(w,a[:3]+(a[-1]+1,))==0
    assert ordered_count([1,1,1],pows([-2,0,1],4))==0
    assert ordered_count([1,2,3],pows([1,0,-1],4,[1,2,3]))==0
    print('BCW 7.3, including collisions/endpoints and rejected data: OK')
    G=s.Matrix([[1,s.S.Half,s.Rational(1,4),s.S.Half],
                [s.S.Half,1,s.S.Half,s.Rational(1,4)],
                [s.Rational(1,4),s.S.Half,1,s.S.Half],
                [s.S.Half,s.Rational(1,4),s.S.Half,1]])
    for perm in it.permutations(range(4)):
        assert recognize(G.extract(perm,perm))==s.Rational(15,16)
    assert recognize((s.ones(3)+s.eye(3))/2)==s.Rational(27,32)
    bad=G.copy(); bad[0,2]=bad[2,0]=s.Rational(1,5)
    assert recognize(bad) is None and recognize(G[:3,:3]) is None
    print('Intrinsic pair test, order 3 and every relabelling of order 4: OK')
    z=s.symbols('z')
    P=poly([0,0,0,2,2,5],z);Q=poly([0,0,2,7,7],z)
    C=companion(P);D=companion(Q)
    delta=s.kronecker_product(C,s.eye(D.rows))-s.kronecker_product(s.eye(C.rows),D)
    assert delta.rows-delta.rank()==P.gcd(Q).degree()==3
    print('Hankel / derivative Smith diagonals:',local(P))
    for v in [Q,poly([1],z),poly([2,2,2,2],z),s.Poly((z*z+1)**3*(z-3)**2,z)]:
        local(v)
    # Check divisibility with a common real parameter t. D is strictly monotone
    # on the half-period, so its values may be labelled by folded rational phase.
    tokens={m:Counter(s.Rational(min(j,m-j),m) for j in range(m)) for m in range(1,61)}
    for m,n in it.product(tokens,repeat=2):
        assert tokens[m]&tokens[n]==tokens[gcd(m,n)]
    print('Folded-phase gcd tests:',len(tokens)**2)
    mp.dps=85
    def samples(m,t):
        K=mp.ellipk(t)
        return [mp.ellipfun('dn',2*j*K/m,t) for j in range(m)]
    def U(m,t): return mp.fsum(samples(m,t))
    def recover(m,u):
        l,r=mp.mpf(0),mp.mpf(1)
        for _ in range(200):
            c=(l+r)/2
            if U(m,c)>u: l=c
            else: r=c
        return (l+r)/2
    for m in [3,5,8]:
        t=mp.mpf(2)/5
        vals=samples(m,t); u=mp.fsum(vals)
        tr=recover(m,u)
        assert abs(tr-t)<mp.mpf('1e-58')
        v=mp.fsum(a*a for a in vals); w=mp.fsum(a**3 for a in vals)
        x=(2*w-(2-t)*u)/u**3
        rhs=mp.fsum(a**2 for a in samples(3*m,t))
        lhs=3*v+u**2*(mp.fsum(a*a for a in samples(3,x))-3)
        assert abs(lhs-rhs)<mp.mpf('1e-65')
    print('Numerical inversion of a single sum and composition, m=3,5,8: OK')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run without -O')
    tests()

