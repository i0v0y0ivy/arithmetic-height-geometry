#!/usr/bin/env python3
"""Rebuild modular equations and weights from pairings. Python 3.10+, sympy, mpmath.
Run python Pi-Pairing.py or pass positive levels. No modular polynomial table.
Equation and weight routines are exact. Independent numerical checks use mpmath.
"""
import sys
from functools import lru_cache
from math import gcd, factorial
import sympy as sp
from mpmath import mp

X,Y,Z,H = sp.symbols('X Y Z H')
half=sp.Rational(1,2)

def integer(n,d):
    a,b=divmod(n,d)
    if b: raise ArithmeticError((n,d))
    return a

def degree(m):
    if m<1: raise ValueError('a positive integer is required')
    d=m
    for p in sp.factorint(m):
        if p!=2: d=d//int(p)*(int(p)+1)
    return d

def conv(a,b,N):
    out=[0]*(N+1)
    for i,x in enumerate(a[:N+1]):
        if x:
            for j in range(min(len(b),N+1-i)):
                if b[j]: out[i+j]+=x*b[j]
    return out

def L_series(N):
    # L=16q V, W=sqrt(V(q^2)), V*(1+4qW)^2=W.
    if N==0: return [0]
    v=[1]; w=[1]
    for n in range(1,N):
        w.append(0 if n%2 else integer(v[n//2]-sum(w[i]*w[n-i] for i in range(2,n,2)),2))
        vw=sum(w[i]*v[n-1-i] for i in range(0,n,2))
        vww=sum(v[i]*v[n-2-2*i] for i in range(n//2))
        v.append(w[n]-8*vw-16*vww)
    return [0]+[16*c for c in v]

def odd_equation(n):
    assert n>0 and n%2==1
    d=degree(n); N=n*d
    hs=[[1]+[0]*d]; lp=[[1]+[0]*d]; sums=[None]
    L=L_series(N); power=[1]; rows=[]
    for a in sp.divisors(n):
        a=int(a); c=n//a
        for s in sp.divisors(gcd(a,c)):
            s=int(s); mu=int(sp.mobius(s))
            if mu: rows.append((a//s,c//s,mu*c//s))
    for j in range(1,d+1):
        power=conv(power,L,N); lp.append(power[:d+1])
        tr=[0]*(d+1)
        for i,k,t in rows:
            for r in range(1,d//i+1):
                tr[r*i]+=t*power[r*k]
        sums.append(tr)
        h=[0]*(d+1)
        for i in range(1,j+1):
            b=conv(hs[j-i],sums[i],d)
            h=[u-v for u,v in zip(h,b)]
        hs.append([integer(u,j) for u in h])
    # Convert q series to polynomials in X=L(q), using triangularity.
    P=0
    for j,g in enumerate(hs):
        g=g[:]
        for i in range(d+1):
            c=sp.Rational(g[i],16**i)
            if c:
                P+=c*X**i*Y**(d-j)
                for k in range(i,d+1): g[k]-=c*lp[i][k]
        assert not any(g)
    return sp.expand(P)

@lru_cache(None)
def equation(m):
    d=degree(m)
    if m%2: p=odd_equation(m)
    else:
        p=sp.resultant(equation(m//2).subs(Y,Z),
                    Z**2*(1+Y)**2-4*(2-Z)**2*Y,Z)
    p=sp.Poly(p,X,Y,domain=sp.QQ).clear_denoms(convert=True)[1].primitive()[1]
    assert p.degree_list()==(d,d)
    return p.as_expr()

def check_series(m,p):
    # Independent coefficient check beyond the Newton reconstruction.
    d=degree(m); N=2*d*d+2
    f=L_series(N); v=[[1]+[0]*N]
    for i in range(d): v.append(conv(v[-1],f,N))
    total=[0]*(N+1)
    for (i,j),c in sp.Poly(p,X,Y).terms():
        for k in range(N//m+1):
            a=int(c)*v[j][k]
            if a:
                for b in range(N-m*k+1): total[b+m*k]+=a*v[i][b]
    assert not any(total)

def first_root(m,prec=65):
    p=equation(m).subs(X,half)
    factors=sp.factor_list(p,Y)[1]
    # Isolate only the smallest positive root. Other roots may be huge.
    pf=[(sp.Poly(f,Y,domain=sp.ZZ),e) for f,e in factors]
    a,b=sp.S.Zero,sp.Rational(1,16**(m-1))
    def count(r,s):
        return [(f,e,int(f.count_roots(r,s))) for f,e in pf]
    if not any(c for _,_,c in count(a,b)): b=sp.S.One
    while True:
        hits=[(f,e,c) for f,e,c in count(a,b) if c]
        if len(hits)==1 and hits[0][2]==1: break
        h=(a+b)/2
        if any(c for _,_,c in count(a,h)): b=h
        else: a=h
    f,e,_=hits[0]
    assert e==1
    eps=sp.Rational(1,10**(prec+4*m+10))
    if f.eval(b)==0: a=b
    else:
        sign=f.eval(a)>0
        while b-a>eps or a==0 or b==1:
            h=(a+b)/2; value=f.eval(h)
            if value==0:
                a=b=h
                break
            if (value>0)==sign: a=h
            else: b=h
    assert 0<a<=b<1
    return f.as_expr(),a,b

def reduce_mod(z,f):
    n,d=sp.fraction(sp.cancel(z))
    f=sp.Poly(f,Y,domain=sp.QQ)
    u=sp.Poly(n,Y,domain=sp.QQ).rem(f)
    v=sp.Poly(d,Y,domain=sp.QQ).rem(f)
    return (u*v.invert(f)).rem(f).as_expr()

def weights(m,f):
    # Exact Q[Y]/(f). Y denotes the selected x_m.
    p=equation(m)
    def red(z): return reduce_mod(z,f)
    def der(i,j): return red(sp.diff(p,X,i,Y,j).subs(X,half))
    v=red(-der(1,0)/der(0,1))
    u=red(-(der(2,0)+2*der(1,1)*v+der(0,2)*v*v)/der(0,1))
    C=red(2/(2-Y)); y=red((Y/(2-Y))**2)
    A=red(m*C*(1-2*Y+Y*(1-Y)*(1/(2-Y)-u/v**2)))
    return tuple(red(z) for z in (A,2*m*(1-2*y),4*y*(1-y),v,u))

def proof5():
    # These are checks of the result, never inputs to equation(5).
    p=equation(5)
    a,b=sp.symbols('a b')
    z=sp.Poly(sp.expand(sp.prod((1-i*a-j*b)**3-32*i*j*a*b
                   for i in [-1,1] for j in [-1,1])),a,b)
    assert all(i%2==j%2==0 for (i,j),c in z.terms())
    n=sum(c*(X*Y)**(i//2)*((1-X)*(1-Y))**(j//2) for (i,j),c in z.terms())
    assert sp.expand(n-p)==0 or sp.expand(n+p)==0
    g=H**4-24*H**3-34*H**2-24*H+1
    x=1/(1+H**4); D=(1+2*H**4)**2
    P=H*(2*H+1)*(3*H**5+4*H**4+7*H**3+3*H**2-3)
    f,_,_=first_root(5,20)
    A,B,w,_,_=weights(5,f)
    for test in [f,A-5*P/D,B-10*(1-2/D),w-4*(D-1)/D**2]:
        assert reduce_mod(test.subs(Y,x).subs(H,Y),g.subs(H,Y))==0
    print('m=5 at X=1/2:',sp.factor(p.subs(X,half)))
    print('m=5 norm factorization and radical weights: exact')
    # The independent three-term estimate of PI-05, p. 4.
    with mp.workdps(90):
        a0=6+3*mp.sqrt(5)
        h=a0+mp.sqrt(a0*a0-1)
        den=(1+2*h**4)**2
        p0=h*(2*h+1)*(3*h**5+4*h**4+7*h**3+3*h**2-3)
        z0=(den-1)/(64*den**2)
        a1,b1=5*p0/den,10*(1-2/den)
        partial=sum((a1+b1*j)*factorial(4*j)*z0**j/factorial(j)**4 for j in range(3))
        bound=369600*(a1+3*b1)*z0**3/(1-4*(256*z0)/3)
        err=1/mp.pi-partial
        assert 0<err<bound<mp.mpf('1.32e-34')
        print('m=5 three-term absolute error for 1/pi (numerical):',mp.nstr(err,14))


def moments(m,t):
    # Cross-check only: these elliptic functions are not used for exact outputs.
    K=mp.ellipk(t); dn=mp.ellipfun('dn')
    vals=[dn(2*j*K/m,t) for j in range(m)]
    U,V,W=[mp.fsum(a**j for a in vals) for j in (1,2,3)]
    x=(2*W-(2-t)*U)/U**3
    return U,V,W,x

def higher(m,t,U,V,x,top):
    # Coefficients in increasing powers. Evaluate each trace at w=1.
    p=[[mp.mpf(m)],[0,U],[V-U**2,0,U**2]]
    for l in range(1,top-1):
        out=[mp.mpf(0)]*(l+3)
        for k,a in enumerate(p[l]):
            out[k]+=a*(l*l*(2-t)-U*U*k*k*(2-x))
            if k>=2: out[k-2]+=a*U*U*k*(k-1)*(1-x)
            out[k+2]+=a*U*U*k*(k+1)
        if l>1:
            for k,a in enumerate(p[l-2]): out[k]-=l*(l-1)*(1-t)*a
        p.append([a/(l*(l+1)) for a in out])
    return [mp.fsum(a) for a in p]

def num(x):
    a,b=sp.fraction(x)
    return mp.mpf(int(a))/int(b)

def level(m):
    P=equation(m)
    check_series(m,P)
    prec=110+10*m
    mp.dps=prec
    f,a,b=first_root(m,prec)
    A,B,w,v,u=weights(m,f)
    # Test lossless recovery of x_m from w via four preimages and Euclid.
    h=sp.Poly(f,Y,domain=sp.QQ)
    z=(Y/(2-Y))**2; W=4*z*(1-z)
    minimal_w=sp.Poly(sp.resultant(f,sp.together(W-Z).as_numer_denom()[0],Y),Z)
    assert minimal_w.sqf_part().degree()==h.degree()
    root=(a+b)/2
    x0=num(root)
    alpha,beta,omega=[num(e.subs(Y,root)) for e in (A,B,w)]
    t=mp.mpf('0.5')
    U,V,S3,x=moments(m,t)
    y=(x/(2-x))**2
    aa=m*((2*V-m)/(U**2*(2-x))-2*x/(2-x)**2)
    bb=2*m*(1-2*y)
    ww=4*y*(1-y)
    def same(r,s):
        assert abs(r-s)<mp.mpf('1e-54')*max(abs(r),abs(s),mp.mpf('1e-35')),(m,r,s)
    for r,s in [(alpha,aa),(beta,bb),(omega,ww),(x0,x)]: same(r,s)
    # Recover the first 10 power sums and independently test the series.
    D=[mp.ellipfun('dn',2*j*mp.ellipk(t)/m,t) for j in range(m)]
    for k,r in enumerate(higher(m,t,U,V,x,10)): same(r,mp.fsum(a**k for a in D))
    term=mp.mpf(1); total=mp.mpf(0)
    for j in range(250):
        total+=(alpha+beta*j)*term
        term*=omega*mp.fprod(4*j+i for i in range(1,5))/(256*(j+1)**4)
        if term<mp.mpf('1e-72'): break
    same(total,1/mp.pi)
    print('m=%2d d=%2d deg(x)=%2d x=%s A=%s B=%s -log10(w)=%s' %
          (m,degree(m),h.degree(),*(mp.nstr(v,13) for v in (x0,alpha,beta,-mp.log10(omega)))))

def composition():
    mp.dps=125
    for m,n in [(2,3),(3,2),(3,3),(3,4),(5,2)]:
        t=mp.mpf(2)/5
        U,V,_,x=moments(m,t); u,v,_,y=moments(n,x)
        c,d,_,z=moments(m*n,t)
        assert max(abs(c-U*u),abs(d-n*V-U**2*(v-n)),abs(y-z))<mp.mpf('1e-88')
    for m,n in [(2,3),(2,4),(3,5)]:
        res=sp.resultant(equation(m).subs(Y,Z),equation(n).subs(X,Z),Z)
        assert sp.cancel(res/equation(m*n)).is_Rational
    print('5 moment compositions and 3 exact resultants: OK')


def exact_samples(M):
    # Work in the single field Q(x_M) for all divisors of M.
    f=sp.Poly(first_root(M,20)[0],Y)
    K=sp.QQ.alg_field_from_poly(f,alias="x",root_index=int(f.count_roots(-sp.oo,0)))
    R=K.poly_ring(Z); z=R.gens[0]
    zero,one,root=K.zero,K.one,K.unit
    rat=lambda a:K.convert(a)
    t=rat(half); polys={}
    def specialize(p,x,y):
        return sum((rat(c)*x**i*y**j if not hasattr(y,'ring')
                    else y**j*(rat(c)*x**i)) for (i,j),c in sp.Poly(p,X,Y).terms())
    for m in map(int,sp.divisors(M)):
        p=equation(m)
        left=specialize(p,t,z)
        right=R.zero
        for (i,j),c in sp.Poly(equation(M//m),X,Y).terms():
            right+=z**i*(rat(c)*root**j)
        g=left.gcd(right).monic()
        assert g.degree()==1
        x=-g.get((0,),zero)
        def der(i,j): return specialize(sp.diff(p,X,i,Y,j),t,x)
        v=-der(1,0)/der(0,1)
        u=-(der(2,0)+rat(2)*der(1,1)*v+der(0,2)*v*v)/der(0,1)
        C=rat(2)/(rat(2)-x)
        A=rat(m)*C*(one-rat(2)*x+x*(one-x)*(C*t-u/v**2))
        U2=rat(m)*v/(rat(4)*x*(one-x))
        V=rat(m)*t+U2*(A/(rat(m)*C)+x/(rat(2)-x))
        # P_l/U^l via the ODE, moments at s=1.
        ps=[[rat(m)],[zero,one],[V/U2-one,zero,one]]
        for l in range(1,m-1):
            b=[zero]*(l+3)
            for k,a in enumerate(ps[l]):
                b[k]+=a*(rat(l*l)*(rat(2)-t)/U2-rat(k*k)*(rat(2)-x))
                if k>=2: b[k-2]+=a*rat(k*(k-1))*(one-x)
                b[k+2]+=a*rat(k*(k+1))
            if l>1:
                for k,a in enumerate(ps[l-2]):
                    b[k]-=a*rat(l*(l-1))*(one-t)/U2**2
            ps.append([a/rat(l*(l+1)) for a in b])
        sums=[sum(b,zero) for b in ps]
        co=[one]
        for j in range(1,m+1):
            co.append(-sum((co[j-i]*sums[i] for i in range(1,j+1)),zero)/rat(j))
        norm=sum((z**(m-j)*c for j,c in enumerate(co)),R.zero)
        repeated=norm.gcd(norm.diff(z))
        singles=norm.exquo(repeated**2)
        assert singles.degree()==(1 if m%2 else 2)
        if m%2: U=-one/singles[(0,)]
        else:
            k=singles[(0,)]*U2
            assert k*k==one-t
            U=-(one+k)/singles[(1,)]
        assert U*U==U2
        poly=sum((z**(m-j)*(c*U**j) for j,c in enumerate(co)),R.zero)
        assert not poly.rem(z-1)
        polys[m]=poly
    for i in polys:
        for j in polys:
            assert polys[i].gcd(polys[j])==polys[gcd(i,j)]
    print('exact recovery, simple roots and sample gcds for every divisor pair of',M,': OK')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run without -O for the exact assertions.')
    levels=list(map(int,sys.argv[1:])) or list(range(1,11))
    for m in levels: level(m)
    proof5(); composition()
    for M in (6,10,12): exact_samples(M)
    print('All assertions passed. Use equation(m), first_root(m), weights(m,first_root(m)[0]).')

