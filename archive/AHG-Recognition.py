"""AHG-Recognition (Python 3.10+, standard library only).

Small exact verification routines for the research note. They do not decide
the full first-order and permutation-group conditions on an infinite input.
The cost routine is given opaque tags and a Boolean ternary test only.
Its finite sample must contain representatives of all mod-p vectors and
enough backgrounds to realize all normalized hyperplanes.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from collections import Counter
from random import Random


def threshold(test, N, *tags):
    """Depth through which a nested family of zero tests is true."""
    return next((k-1 for k in range(1,N+1) if not test(k,*tags)),N)


def log_exact(x,p):
    n=0
    while x>1 and x%p==0:
        x//=p
        n+=1
    if x!=1:
        raise ValueError("expected positive prime power")
    return n


def obstruction(tags,p,N,test,expected_rank=None):
    """Compute a local obstruction using equations of pages 13 and 14.
    Use only on a complete sample as described above, at N >= s_p + 1.
    expected_rank provides a useful check, not an independent certificate.
    """
    tags=tuple(tags)
    if p<2 or N<1 or not tags:
        raise ValueError("invalid parameters")
    @lru_cache(None)
    def v(x,y,z):
        return threshold(test,N,x,y,z)
    t={(y,z): min(v(x,y,z) for x in tags) for y,z in product(tags,repeat=2)}
    axes={z:min(t[y,z] for y in tags) for z in tags}
    hyperplanes={frozenset(x for x in tags if v(x,y,z)>s)
                 for (y,z),s in t.items() if s<N}
    profile={x:tuple(x in H for H in hyperplanes) for x in tags}
    zero={x for x in tags if all(profile[x])}

    def count(S):
        if not zero or not zero.issubset(S):
            raise ValueError("sample omits zero or is inconsistent")
        return 1+(p-1)*(len({profile[x] for x in S})-1)

    b=log_exact(count(tags),p)
    if b<1 or (expected_rank is not None and b!=expected_rank):
        raise ValueError("insufficient profiles or wrong rank")
    if len(hyperplanes)!=(p**b-1)//(p-1):
        raise ValueError("incomplete dual directions")
    K={x for x in tags if all(v(x,y,z)>0 for y,z in t)}
    def perp(x,w):
        return all(v(x,w,z)>s for z,s in axes.items() if s<N)
    values=[]
    for x in K-zero:
        B={w for w in tags if perp(x,w)}
        U={u for u in K if all(perp(u,w) for w in B)}
        den=b-log_exact(count(B),p)
        if den<=0:
            raise ValueError("backgrounds do not detect nonzero products")
        values.append(F(log_exact(count(U),p),den))
    cost=max(values,default=F(0))
    if cost.denominator!=1:
        raise ValueError("inconsistent maximum")
    return dict(rank=b,hyperplanes=len(hyperplanes),kernel=count(K),
                obstruction=int(cost))


def weighted_count(points,contexts,p,k,N,test):
    """Page 15. Each context is a pair of labels. The sample must contain
    every mod p^k vector and enough normalized probes at all levels <= k.
    """
    points,contexts=tuple(points),tuple(contexts)
    probes=[]
    for u,v in contexts:
        vals=[threshold(test,N,x,u,v) for x in points]
        t=min(vals)
        if t+k<=N:
            probes.append([min(k,a-t) for a in vals])
    if not probes:
        raise ValueError("no usable probes")
    all_rows=set()
    invisible=set()
    for x,col in zip(points,zip(*probes)):
        all_rows.add(col)
        if all(test(k,x,u,v) for u,v in contexts):
            invisible.add(col)
    def weight(rows):
        answer=0
        for r in rows:
            j=k-min(r)
            answer+=1 if not j else (p-1)*p**(j-1)
        return answer
    return weight(all_rows),weight(invisible)


def solve(A,v):
    rows=[list(map(F,row))+[F(t)] for row,t in zip(A,v)]
    b=len(rows)
    for j in range(b):
        h=next(i for i in range(j,b) if rows[i][j])
        rows[j],rows[h]=rows[h],rows[j]
        d=rows[j][j]
        rows[j]=[t/d for t in rows[j]]
        for i in range(b):
            if i!=j:
                rows[i]=[a-rows[i][j]*b0 for a,b0 in zip(rows[i],rows[j])]
    return tuple(row[-1] for row in rows)


def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))


def times(n,a):
    return tuple(n*x for x in a)


def candidate_operators(basis,backgrounds,equal,bound=8):
    """Recover candidate left multipliers on a known additive basis
    beginning with a candidate e. equal(a,b,y,z) supplies a Boolean only.
    The search bound applies to numerator/denominator of slice ratios.
    This does not replace the universal transfer checks.
    """
    e=basis[0]
    n=len(basis)
    if len(backgrounds)!=n:
        raise ValueError("choose one independent background per dimension")
    def ratio(x,y,z):
        if equal(e,times(0,e),y,z):
            raise ValueError("normalizing value vanishes")
        for den in range(1,bound+1):
            for num in range(-bound,bound+1):
                if equal(times(den,x),times(num,e),y,z):
                    return F(num,den)
        raise ValueError("increase the ratio bound")
    A=[[ratio(x,e,z) for x in basis] for z in backgrounds]
    ops=[]
    for i,x in enumerate(basis):
        if i==0:
            ops.append(tuple(tuple(int(k==j) for k in range(n)) for j in range(n)))
            continue
        cols=[]
        for j,a in enumerate(basis):
            rhs=[]
            for row,z in zip(A,backgrounds):
                delta=int(row[i]==0)
                y=plus(x,times(delta,e))
                mu=ratio(a,y,z)
                rhs.append((row[i]+delta)*mu-delta*row[j])
            col=solve(A,rhs)
            if any(t.denominator!=1 for t in col):
                raise ValueError("nonintegral candidate")
            cols.append(tuple(map(int,col)))
        ops.append(tuple(zip(*cols)))
    calibrated=all(sum(M[k][k] for k in range(n))==n*ratio(x,e,e)
                   for M,x in zip(ops,basis))
    return ops,calibrated


def tensor_counts(valuations,n,p):
    """Exponent distribution without allocating a b^n by b^n matrix."""
    hist=Counter({0:1})
    for _ in range(n):
        new=Counter()
        for i,c in hist.items():
            for v in valuations:
                new[i+v]+=c
        hist=new
    def logp_N(k):
        return sum(c*max(0,k-v) for v,c in hist.items())
    return hist,logp_N


def demo_movement():
    def ordinary(a,b,y,z):
        r,s=(a[0]-b[0],a[1]-b[1])
        for t,u in (y,z):
            r,s=r*t+2*s*u,r*u+s*t
        return r==0
    M,ok=candidate_operators([(1,0),(0,1)],[(1,0),(1,1)],ordinary)
    assert ok and M[1]==((0,2),(1,0))
    print("sqrt(2):",M[1],"ordinary trace line:",ok)

    def weighted(a,b,y,z):
        return (a[0]-b[0])*y[0]*z[0]+2*(a[1]-b[1])*y[1]*z[1]==0
    for e in product([-1,1],repeat=2):
        M,ok=candidate_operators([e,(0,1)],[(1,0),(0,1)],weighted)
        assert not ok
    print("weighted example: all 4 cyclic candidates fail ordinary trace")


def order_table(d,p,m,case):
    scale=[1]+[p**(2*m*i if case=="A" else d*m) for i in range(1,d)]
    @lru_cache(None)
    def tr(x,y,z):
        # Only terms whose total exponent is a multiple of d contribute.
        total=0
        for i,j in product(range(d),repeat=2):
            k=(-i-j)%d
            total+=x[i]*y[j]*z[k]*scale[i]*scale[j]*scale[k]*2**((i+j+k)//d)
        return d*total
    return tr


def direct_bottom(d,p,m,case,n):
    """Independent check: intersect kernels of radical generator matrices
    in the actual tensor basis over F_p, not using the cost power formula.
    The calculation is specific to the two local examples of page 17,
    whose residue field is F_p and radical is generated by the nonunit
    basis vectors in the individual slots.
    """
    scale=[1]+[p**(2*m*i if case=="A" else d*m) for i in range(1,d)]
    keys=list(product(range(d),repeat=n))
    ix={v:i for i,v in enumerate(keys)}
    dims=len(keys)
    piv={}
    for j,g in product(range(n),range(1,d)):
        M=[[0]*dims for _ in keys]
        for k,v in enumerate(keys):
            carry,r=divmod(v[j]+g,d)
            coef,rem=divmod(scale[v[j]]*scale[g]*2**carry,scale[r])
            assert rem==0
            M[ix[v[:j]+(r,)+v[j+1:]]][k]=coef%p
        for row in M:
            while any(row):
                i=next(i for i,t in enumerate(row) if t)
                if i in piv:
                    row=[(x-row[i]*y)%p for x,y in zip(row,piv[i])]
                else:
                    a=pow(row[i],-1,p)
                    piv[i]=[x*a%p for x in row]
                    break
    return dims-len(piv)


def demo_orders(d=3,p=2,m=1):
    s=2*d*m
    a=2*d
    while a%p==0:
        a//=p
        s+=1
    A,B=(order_table(d,p,m,t) for t in ("A","B"))
    basis=[tuple(int(i==j) for i in range(d)) for j in range(d)]
    assert all(A(x,y,basis[0])==B(x,y,basis[0]) for x,y in product(basis,repeat=2))
    assert all((A(*vs)-B(*vs))%p**s==0 for vs in product(basis,repeat=3))
    assert any((A(*vs)-B(*vs))%p**(s+1)!=0 for vs in product(basis,repeat=3))
    # Lifts z with B_trace z = 2*d*p^(2*d*m)*a0 for all mod-p directions a0.
    reps=list(product(range(p),repeat=d))
    lifts=[(2*p**(2*d*m)*x[0],)+tuple(reversed(x[1:])) for x in reps]
    coords=list(dict.fromkeys(reps+lifts))
    Random(19).shuffle(coords)
    names={f"L{i}":v for i,v in enumerate(coords)}
    for title,T,wanted in (("A",A,1),("B",B,d-1)):
        def oracle(k,x,y,z):
            return T(names[x],names[y],names[z])%p**k==0
        result=obstruction(names,p,s+1,oracle,d)
        assert result["obstruction"]==wanted
        bottom=[direct_bottom(d,p,m,title,j) for j in (1,2,3)]
        assert bottom==[result["obstruction"]**j for j in (1,2,3)]
        print("p",p,"d",d,"case",title,"depth",s+1,"tags",len(names),result,
              "direct tensor kernel dimensions",bottom)
    # Independent check of the tensor exponent and a small direct grid.
    nu0=0
    a=d
    while a%p==0:
        nu0+=1
        a//=p
    vals=[nu0]+[s]*(d-1)
    for n in (1,2,3,10):
        hist,count=tensor_counts(vals,n,p)
        assert sum(hist.values())==d**n
        assert sum(i*c for i,c in hist.items())==n*d**(n-1)*sum(vals)
        if n<=3:
            assert hist==Counter(sum(t) for t in product(vals,repeat=n))
            for k in range(n*s+2):
                assert count(k)==sum(max(k-sum(t),0) for t in product(vals,repeat=n))


def demo_profiles():
    # The ordinary trace of x*1*z on Z[sqrt(2)].
    def test(j,x,u,z):
        assert u==(1,0)
        return (2*x[0]*z[0]+4*x[1]*z[1])%2**j==0
    for k in range(1,5):
        xs=list(product(range(2**k),repeat=2))
        cs=[((1,0),(2*a,b)) for a,b in xs if a%2 or b%2]
        cs.append(((1,0),(1,0)))
        total,missing=weighted_count(xs,cs,2,k,k+2,test)
        direct=sum(1 for x,y in xs if 2*x%2**k==4*y%2**k==0)
        assert total==4**k and missing==direct==2**(min(k,1)+min(k,2))
        print("kernel depth",k,"total",total,"invisible",missing)


if __name__=="__main__":
    demo_movement()
    demo_profiles()
    demo_orders()
    demo_orders(d=4)
    demo_orders(d=3,p=3)
