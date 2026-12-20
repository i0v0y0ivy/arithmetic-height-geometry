#!/usr/bin/env python3
"""Exact examples for One-Theta.tex. Run using Python 3 and SymPy.
All rank-two tables of height <= 1 are enumerated independently.
The inverse step sees ONLY the set of nonzero indices, without their coefficients.
"""
from collections import Counter
from itertools import product
from math import isqrt
import sympy as sp

if not __debug__:
    raise RuntimeError("Use normal Python, not -O.")

def matrix2(c):
    a,b,h,k,f,g = c
    return ((a,h,b,k),(h,f,k,g))

def disc2(c):
    """Return None for nonunital or nonassociative laws on Z^2."""
    A,B=matrix2(c)
    def matmul(X,Y):
        a,b,c,d=X
        e,f,g,h=Y
        return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
    if matmul(A,B)!=matmul(B,A):
        return None
    # The two (flattened) operators must have an integral linear
    # combination equal to I. Check all pairs of pivot rows via Cramer.
    ident=(1,0,0,1)
    for i in range(4):
        for j in range(i+1,4):
            d=A[i]*B[j]-A[j]*B[i]
            if not d:
                continue
            u=ident[i]*B[j]-ident[j]*B[i]
            v=A[i]*ident[j]-A[j]*ident[i]
            if u%d or v%d or any(u*a+v*b!=d*r for a,b,r in zip(A,B,ident)):
                return None
            def tr(X):
                return X[0]+X[-1]
            return tr(matmul(A,A))*tr(matmul(B,B))-tr(matmul(A,B))**2
    return None

def pars(n,H):
    K=n*n*(n+1)//2
    L=K+1
    B=int(sp.nextprime(16*n*(L+2)*(n*H)**2))
    m=B**(2*L)
    return K,L,B,m,m*m

def shear(c,n,H):
    # Return the integral matrix m S(1/B).
    K,L,B,m,M=pars(n,H)
    assert len(c)==K
    N=n*n
    table=[sp.zeros(n) for j in range(n)]
    labels=[(i,j,l) for i in range(n) for j in range(i,n) for l in range(n)]
    for z,(i,j,l) in zip(c,labels):
        table[l][i,j]=table[l][j,i]=z
    P=(B**L+1)*sp.eye(N)
    for h,(i,j,l) in enumerate(labels,1):
        E=sp.zeros(n)
        E[i,j]=E[j,i]=1
        P+=B**(L-h)*sp.kronecker_product(E,table[l])
    assert P.T==P
    return P

def ball(d,T):
    if d==0:
        yield ()
        return
    q=isqrt(T)
    for x in range(-q,q+1):
        for y in ball(d-1,T-x*x):
            yield (x,)+y

def forward(catalogue,n,H):
    K,L,B,m,M=pars(n,H)
    N=n*n
    I=sp.eye(N)
    J=sp.zeros(N).row_join(I).col_join((-I).row_join(sp.zeros(N)))
    # (1+1/(16n))^2 (2n+1) < 2n+2 entails this ball is sufficient.
    pts=[(x,sum(t*t for t in x)) for x in ball(N,2*n+1)]
    ys={h:[y for y,d in pts if d<=2*n+1-h] for h in range(2*n+2)}
    coefficients=Counter()
    for c in catalogue:
        P=shear(c,n,H)
        G=(M*I+P.T*P).row_join(m*P.T).col_join((m*P).row_join(M*I))
        assert G*J.T*G*J==M**2*sp.eye(2*N)
        assert G.det()==M**(2*N)
        assert G[0,0]%B==1
        A=[[int(q) for q in row] for row in P.tolist()]
        for x,d in pts:
            px=tuple(sum(a*b for a,b in zip(row,x)) for row in A)
            for y in ys[d]:
                h=M*d+sum((a+m*b)**2 for a,b in zip(px,y))
                if 0<h<=(2*n+1)*M:
                    coefficients[h]+=1
    return coefficients

def decode(support):
    M=min(support)
    (B,f),=sp.factorint(M).items()
    B=int(B)
    assert f%4==0 and sp.isprime(B)
    L=f//4
    K=L-1
    n=1
    while n*n*(n+1)<2*K:
        n+=1
    assert n*n*(n+1)==2*K
    extracted=set()
    trial=0
    for h in support:
        if not 1<=h<=(2*n+1)*M:
            continue
        low=h
        digits=[]
        for _ in range(4*L+1):
            x=low%B
            if x>B//2:
                x-=B
            low=(low-x)//B
            digits.append(x)
        a=digits[::-1]
        assert low==0
        if a[0]!=2*n or a[L]!=2*n:
            continue
        t=[]
        for i in range(n):
            for j in range(i,n):
                for l in range(n):
                    v=a[L+1+len(t)]
                    size=2 if i==j else 4
                    assert v%size==0
                    t.append(v//size)
        trial+=1
        if n==2 and disc2(t) is not None:
            extracted.add(tuple(t))
    return n,extracted,trial

def rank_two():
    tables={delta:[c for c in product(range(-1,2),repeat=6) if disc2(c)==delta]
            for delta in (0,1,-3,5)}
    supports={}
    for d,cs in tables.items():
        assert cs
        coeff=forward(cs,2,1)
        supports[d]=set(coeff)
        n,got,trial=decode(supports[d])
        assert n==2 and got==set(cs)
        M=min(coeff)
        assert coeff[M]==8*len(cs) and coeff[2*M]==24*len(cs)
        print("disc",d,"tables",len(cs),"levels",len(coeff),"points",sum(coeff.values()),
              "first two",coeff[M],coeff[2*M],"candidate levels",trial,
              "recovered",len(got),"equality verified")
    N=4
    K,L,B,m,M=pars(2,1)
    v=sp.Matrix([1,0,0,1])
    for d,cs in tables.items():
        for c in cs:
            u=m*v+shear(c,2,1)*v
            index=int(M*v.dot(v)+u.dot(u))
            assert [e for e in supports if index in supports[e]]==[d]
    print("Single-index tests passed for every minimal table.")
    print("B,M =",pars(2,1)[2],pars(2,1)[-1])

def local_twins():
    P=sp.Matrix([[2,1],[1,12]])
    Q=sp.Matrix([[4,1],[1,6]])
    assert P.det()==Q.det()==23
    for c,T in [(2,sp.diag(2,1)),(3,sp.Matrix([[0,3],[1,0]]))]:
        assert T.T*P*T==c*Q and abs(T.det())==c
    for mod in range(2,101):
        # Assemble the two similitudes by Chinese remainders.
        a=mod & -mod
        b=mod//a
        e=0 if a==1 else b*pow(b,-1,a)
        T=e*sp.Matrix([[0,3],[1,0]])+(1-e)*sp.diag(2,1)
        c=3*e+2*(1-e)
        assert sp.gcd(c*T.det(),mod)==1
        assert all(x%mod==0 for x in T.T*P*T-c*Q)
    for G in (P,Q):
        # Both quadratic forms dominate a^2+b^2.
        cnt=Counter()
        for a,b in ball(2,24):
            if a or b:
                v=sp.Matrix([a,b])
                h=int(v.dot(G*v))
                if h<=24:
                    cnt[h]+=1
        print("intrinsic coefficients to 24:",sorted(cnt.items()))
        assert cnt[2]==(2 if G==P else 0)
    J=sp.Matrix([[0,-1],[1,0]])
    assert all(J.T*G*J==G.adjugate() for G in (P,Q))


def layer_base(n):
    b=2
    while b<=n:
        b*=b
    return b

def times_factor(Q,a,v):
    out=Counter(Q)
    for k,z in Q.items():
        out[k+a]-=v*z
    return {k:z for k,z in out.items() if z}

def valuation(x,p):
    assert x!=0
    x=abs(x)
    if p==2:
        return (x & -x).bit_length()-1
    divisors=[]
    q=p
    while x%q==0:
        divisors.append(q)
        x//=q
        q=q*q
    k=(1<<len(divisors))-1
    for i in reversed(range(len(divisors))):
        if x%divisors[i]==0:
            x//=divisors[i]
            k+=1<<i
    return k

def digits(x,b):
    t=[]
    while x:
        t.append(x%b)
        x//=b
    return t

def forward_local(branches,p):
    n=sum(f*sum(h) for f,h in branches)
    b=layer_base(n)
    Q={0:1}
    for f,h in branches:
        assert h[0]==1 and all(i>0 for i in h)
        a=f*sum(t*b**j for j,t in enumerate(h))
        Q=times_factor(Q,a,p**((a-f)//2))
    return Q

def recover_local(Q,p):
    W=max(Q)
    r0=W-2*valuation(Q[W],p)
    if W==r0:
        b=layer_base(W)
    else:
        exponent=valuation(W-r0,2)
        k=1<<(exponent.bit_length()-1)
        b=1<<k
    ranks=digits(W,b)
    assert ranks[0]==r0 and b==layer_base(sum(ranks))
    branches=[]
    while Q!={0:1}:
        a=min(t for t in Q if t)
        F=digits(a,b)
        f=F[0]
        assert f and all(t%f==0 for t in F)
        h=tuple(t//f for t in F)
        v=p**((a-f)//2)
        mult,rem=divmod(-Q[a],v)
        assert rem==0 and mult>0
        for _ in range(mult):
            branches.append((f,h))
            # exact sparse division by 1-v T^a
            remdict=Counter(Q)
            reduced={}
            while remdict:
                i=min(remdict)
                c=remdict.pop(i)
                if c:
                    assert i+a<=max(Q)
                    reduced[i]=c
                    remdict[i+a]+=v*c
            Q=reduced
    return ranks,sorted(branches)

def ideal_examples():
    cases=[[(1,(1,))],[(1,(1,1))],[(2,(1,)),(1,(1,1))],
           [(2,(1,1)),(1,(1,1)),(1,(1,1))],
           [(2,(1,)),(2,(1,)),(1,(1,))],[(1,(1,3,4))],[(1,(1,5,1,1))],
           [(1,(1,8,8))]]
    for branches in cases:
        for p in (2,3,5):
            Q=forward_local(branches,p)
            ranks,got=recover_local(Q,p)
            assert got==sorted(branches)
            assert sum(ranks)==sum(f*sum(h) for f,h in branches)
            # For small degrees, form the product series by convolution
            # of the two geometrical series attached to each branch,
            # then extract the polynomial from its inverse square root.
            W=max(Q)
            if W<=300:
                u=[1]+[0]*W
                b=layer_base(sum(ranks))
                for f,h in branches:
                    a=f*sum(t*b**j for j,t in enumerate(h))
                    v=p**((a-f)//2)
                    for _ in range(2):
                        for j in range(a,W+1):
                            u[j]+=v*u[j-a]
                A=[1]
                P=[1]
                for j in range(1,W+1):
                    A.append(-sum(u[i]*A[j-i] for i in range(1,j+1)))
                    c=A[j]-sum(P[i]*P[j-i] for i in range(1,j))
                    assert c%2==0
                    P.append(c//2)
                assert {i:z for i,z in enumerate(P) if z}==Q
        print("Local test: ranks",ranks,"base",layer_base(sum(ranks)),
              "degree",max(Q),"recovered",got)


def raw_cube():
    """Test the zero-only reconstruction on F_2[e]/(e^2), using 3 copies.
    The additive generators have order 2, so the symmetric cube is over F_2.
    """
    from itertools import combinations_with_replacement as multisets
    def rank_bits(rows):
        pivots={}
        for r in rows:
            while r:
                j=r.bit_length()-1
                if j not in pivots:
                    pivots[j]=r
                    break
                r^=pivots[j]
        return len(pivots)
    triples=list(multisets(range(6),3))
    number={t:1<<i for i,t in enumerate(triples)}
    table={}
    for i,j,k in product(range(6),repeat=3):
        same=len({i//2,j//2,k//2})<3
        deg=i%2+j%2+k%2
        table[i,j,k]=(number[tuple(sorted((i,j,k)))],0 if same or deg>=2 else 1<<deg)
    pieces=[[j for j in range(6) if x>>j&1] for x in range(64)]
    def zero_records():
        for a,b,c in multisets(range(64),3):
            row=value=0
            for i,j,k in product(pieces[a],pieces[b],pieces[c]):
                u,v=table[i,j,k]
                row^=u
                value^=v
            if value==0:
                yield row
    dim=len(triples)-rank_bits(zero_records())
    # The surjection to the original two-dimensional readout is an isomorphism.
    assert dim==2 and {table[t][1] for t in triples}=={0,1,2}
    constraints=[]
    for i,j,k in product(range(6),repeat=3):
        for bit in (1,2):
            row=0
            for r in range(6):
                if table[r,j,k][1]&bit:
                    row^=1<<(6*i+r)
                if table[i,r,k][1]&bit:
                    row^=1<<(6*j+r)
            constraints.append(row)
    assert 36-rank_bits(constraints)==2
    ident=sum(1<<(6*i+i) for i in range(6))
    nil=sum(1<<(6*i+i+1) for i in (0,2,4))
    for A in (ident,nil):
        assert not any(bin(A&row).count("1")%2 for row in constraints)
    def apply(A,x):
        r=0
        for i in pieces[x]:
            r^=(A>>(6*i))&63
        return r
    assert all(apply(nil,apply(nil,x))==0 for x in range(64))
    assert all(table[i,j,j][1]==0 for i in range(6) for j in (0,2,4))
    # Simultaneous contraction with the other two anchors gives all 6 coordinates.
    for i in range(6):
        assert sum(table[i,j,k][1]<<(2*h)
                   for h,(j,k) in enumerate(((2,4),(0,4),(0,2))))==1<<i
    assert table[0,2,4][1]==1 and table[1,2,4][1]==2
    print("Zero-only cube: dimension 56 ->",dim,"centroid dimension 2, nilpotent verified")


def determinant_check():
    """Separate the projected readings and check the alternating sum."""
    from itertools import permutations
    from fractions import Fraction
    z=sp.Symbol('z')
    for k in range(3,7):
        # One cycle of length j, evaluated before reduction modulo z^m.
        for j in range(2,k+1):
            A=sp.eye(k)
            for i in range(j):
                A[(i+1)%j,i]=z
            readings=0
            for sigma in permutations(range(k)):
                inv=sum(sigma[i]>sigma[l] for i in range(k) for l in range(i+1,k))
                term=sp.prod(A[sigma[i],i] for i in range(k))
                readings+=(-1)**inv*term
            assert readings==1+(-1)**(j-1)*z**j and sp.expand(A.det())==readings
            assert sp.rem(readings-1,z**j,z)==0
            assert sp.rem(readings-1,z**(j+1),z)!=0
    x,y=sp.symbols('x y')
    assert sp.Matrix([[1,x],[-y,1]]).det()==1+x*y
    # In the short interval only x=+-1 and |y|<=1 can contribute.
    seen=set()
    for j in range(1,65):
        for answer in range(2):
            alpha=Fraction(1,2*j+1+answer)
            vals=Counter()
            for a,b in product((-1,0,1),repeat=2):
                q=a*a+(b+a*alpha)**2
                if 1<q<Fraction(5,4):
                    vals[q]+=1
            assert vals=={1+alpha**2:2}
            assert seen.isdisjoint(vals)
            seen.update(vals)
    print("Alternating projections and 128 rational lengths verified.")

if __name__=="__main__":
    determinant_check()
    raw_cube()
    rank_two()
    local_twins()
    ideal_examples()
    print("All checks passed.")
