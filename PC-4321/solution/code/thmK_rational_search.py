#!/usr/bin/env python3
"""Corollary K6 for |lambda|=1 (minimal gauged supergravity) and |lambda|=1/2: longer searches than thmK_coincidences.py.  Units B=1, g:=h/sqrt3, H=3g^2, L'=l'(l'+1), K'=(2-H/2)L', nu=n' or -(n'+1), mu h=2 lambda g.

  thmK_rational_search.py throats N L N3 L3 NP   type (a): (P1),(P2) with n<=N and odd l<=L (L<=31600), (P3) with n<=N3 and odd l<=L3, together with (CS): |lambda|=1 complete in (n',l'); |lambda|=1/2 for n'<=NP and all l'
  thmK_rational_search.py den QMAX NPROC         |lambda|=1: every rational g with denominator <=QMAX, all solutions (nu,l') of (CS)
  thmK_rational_search.py pairs LAMBDA N L       type (b): (CS) with odd l and (CS) with even l' at the same h, n,n'<=N, l,l'<=L (roots with 64-bit mantissa; pairs closer than 1e-12 are tested exactly with the gcd of the two polynomials in g)

(CS) reads K'^2-2aK'+b=0,  a=nu^2 H+2 lambda nu g+2-H/2,  b=H(nu^2-1)(nu^2 H+4 lambda nu g).  If g is not in the field Q(H), its odd and even part in g vanish separately: K'=H(nu^2-1) and -4H(nu^2-1)=0; impossible for l'>=1.
So if H is rational, g is rational.  (If H is a quadratic irrational number from (P3), g in Q(H) requires that the product of the two roots H is the square of a rational number: listed as "irrational candidate".)
For |lambda|=1 a^2-b=(4 nu g+1+3g^2/4)^2-(3/16)(9g^2-4)(4-g^2).  So for g=p/q every nu with a rational root K' comes from a factorisation d*e=3(3p-2q)(3p+2q)(2q-p)(2q+p) with 16pq nu+4q^2+3p^2=+-(d+e)/2: all divisors are tried.
(CS0) has no solution with 4/3<H<4 for |lambda|=1, 1/2: H=16 lambda^2/(3m^2), m=1,2,..."""
import os,sys,math
for v_ in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ.setdefault(v_,'1')
import numpy as np
from fractions import Fraction as Fr
from sympy import factorint, symbols, expand, Poly, Rational, gcd
issq=lambda n: n>=0 and math.isqrt(n)**2==n
def selftest():
    g,nu,K,lam=symbols('g nu K lam'); H=3*g**2; a=nu**2*H+2*lam*nu*g+2-H/2; b=H*(nu**2-1)*(nu**2*H+4*lam*nu*g); q=K**2-2*a*K+b; y=symbols('y'); m=2*lam*g/(nu*0+1)      # mu y = 2 lam nu g
    ok=expand(q-(K**2-2*K*(nu**2*H+2*lam*nu*g+2-H/2)+(nu**2*H-H)*(nu**2*H+4*lam*nu*g)))==0 and expand((a**2-b).subs(lam,1)-((4*nu*g+1+3*g**2/4)**2-(9*g**2-4)*(4-g**2)*3/16))==0
    odd=expand((q-q.subs(g,-g))/2/(4*lam*nu*g)); even=expand((q+q.subs(g,-g))/2); return ok and expand(odd-(-K+H*(nu**2-1)))==0 and expand(even.subs(K,H*(nu**2-1))+4*H*(nu**2-1))==0
def rational_g(N,L,N3,L3):
    """g=|h|/sqrt3 rational: dictionary g -> labels (type,n,l)"""
    hits={}; irr=[]
    def add(g2,lab):
        if issq(g2.numerator) and issq(g2.denominator): hits.setdefault(Fr(math.isqrt(g2.numerator),math.isqrt(g2.denominator)),[]).append(lab)
    l=np.arange(1,L+1,2,dtype=np.int64); LL=l*(l+1)
    for n in range(1,N+1):
        for lab,A in (('P1',2*n*(n-1)),('P2',2*(n+1)*(n+2))):                                         # H=4 LL/(A+LL), 4/3<H<4
            if A==0: continue
            B=A+LL; v=3*LL*B; r=np.sqrt(v.astype(np.float64)).astype(np.int64); m=(3*LL>B)&((r*r==v)|((r+1)**2==v)|((r-1)**2==v))
            for i in np.nonzero(m)[0]: add(Fr(4*int(LL[i]),3*int(B[i])),(lab,n,int(l[i])))
    for n in range(1,N3+1):
        s=n*(n+1)
        for j in range(1,L3+1,2):
            Q=j*(j+1); a=s+Q//2; q2=3*(a*a-a); q1=6*a*Q+2*s-6*Q; q0=12*Q*(Q-2); d=q1*q1-q2*q0      # (P3): q2 H^2-2 q1 H+q0=0
            if d<0: continue
            if issq(d): [add(H/3,('P3',n,j)) for H in (Fr(q1+t*math.isqrt(d),q2) for t in (1,-1)) if Fr(4,3)<H<4]
            elif q0:
                c=Fr(q0,q2)
                if issq(c.numerator) and issq(c.denominator): irr.append((n,j))
    return hits,irr
def cs_all(g):
    """|lambda|=1: all (nu,l') that satisfy (CS) for h=sqrt3 g (sign included)"""
    p,q=g.numerator,g.denominator; f={}; M=1
    for z in (3,3*p-2*q,3*p+2*q,2*q-p,2*q+p):
        M*=z
        for u,e in factorint(abs(z)).items(): f[u]=f.get(u,0)+e
    assert M>0; D=[1]; out=set()
    for u,e in f.items(): D=[d*u**k for d in D for k in range(e+1)]
    for d in D:
        e=M//d
        if d>e or (d+e)%2: continue
        for X in ((d+e)//2,-(d+e)//2):
            t=X-4*q*q-3*p*p
            if t%(16*p*q) or t//(16*p*q) in (0,-1): continue
            nu=t//(16*p*q); a=3*nu*nu*g*g+2*nu*g+2-Fr(3,2)*g*g
            for w in (1,-1):
                Lp=(a+w*Fr((e-d)//2,4*q*q))/(2-Fr(3,2)*g*g)
                if Lp.denominator==1 and Lp>=2 and issq(4*Lp.numerator+1): out.add((nu,(math.isqrt(4*Lp.numerator+1)-1)//2))
    return sorted(out)
SQ=[(m,np.isin(np.arange(m),[i*i%m for i in range(m)])) for m in (64,63,65,11,17,19,23,29,31,37,41,43)]
def cs_upto(g,lam,NP):
    """rational lambda: all (nu,l') with n'<=NP; 2 q^2 l2 (a, sqrt(a^2-b)) are integers"""
    p,q=g.numerator,g.denominator; l1,l2=lam.numerator,lam.denominator; out=[]
    for nus in (np.arange(1,NP+1,dtype=np.int64),-np.arange(2,NP+2,dtype=np.int64)):
        ok=np.ones(len(nus),bool)
        for m,T in SQ:
            n=nus%m; A=(6*l2*p*p%m*n*n+4*l1*p*q%m*n+(4*l2*q*q-3*l2*p*p)%m)%m; B=(12*l2*p*p%m)*((n*n-1)%m)%m*((3*l2*p*p%m*n*n+4*l1*p*q%m*n)%m)%m; ok&=T[(A*A-B)%m]
        for nu in (int(z) for z in nus[ok]):
            A=6*l2*p*p*nu*nu+4*l1*p*q*nu+4*l2*q*q-3*l2*p*p; W=A*A-12*l2*p*p*(nu*nu-1)*(3*l2*p*p*nu*nu+4*l1*p*q*nu)
            if issq(W):
                for w in (1,-1):
                    Lp=Fr(A+w*math.isqrt(W),l2*(4*q*q-3*p*p))
                    if Lp.denominator==1 and Lp>=2 and issq(4*Lp.numerator+1): out.append((nu,(math.isqrt(4*Lp.numerator+1)-1)//2))
    return sorted(set(out))
def den_job(q):
    out=[]
    for p in range(2*q//3,2*q):
        if math.gcd(p,q)==1 and 3*p>2*q and 3*p*p<4*q*q: out+=[(Fr(s*p,q),c) for s in (1,-1) for c in [cs_all(Fr(s*p,q))] if c]
    return out,sum(1 for p in range(2*q//3,2*q) if math.gcd(p,q)==1 and 3*p>2*q and 3*p*p<4*q*q)
def pairs(lam,N,LM,tol=1e-12):
    """roots g of (CS), n,n'<=N, l<=LM: starting values from numpy (double precision), Newton steps with 64-bit mantissa; nearly equal roots (distance<1e-5) with 50 digits"""
    import mpmath as mp
    mp.mp.dps=50; LD=np.longdouble; assert np.finfo(LD).eps<2e-19; lo,hi=2/3,2/math.sqrt(3); G=[]; lab=[]; last=0.; nd=0
    def co(L,nu,T,lf):                                                                                                # (CS) as a polynomial in g, highest power first
        n2=nu*nu; A=3*n2-T(1.5); return [T(2.25)*L*L+3*L*A+9*n2*(n2-1),6*L*lf*nu+12*lf*nu*(n2-1),-6*L*L-4*L*A+6*L,-8*L*lf*nu,(4*L*L-8*L)+0*nu]
    n=np.arange(1,N+1); nu=np.concatenate([n,-(n+1)]); lf=LD(lam.numerator)/LD(lam.denominator); nl=nu.astype(LD)
    for l in range(1,LM+1):
        c=np.array(co(float(l*(l+1)),nu.astype(float),float,float(lam))); C=np.zeros((len(nu),4,4)); C[:,0,:]=-(c[1:]/c[0]).T; C[:,1,0]=C[:,2,1]=C[:,3,2]=1; w=np.linalg.eigvals(C)
        inr=(abs(w.real)>lo-1e-5)&(abs(w.real)<hi+1e-5); r=np.sort(np.where((w.imag==0)&inr,w.real,np.inf),1)
        with np.errstate(invalid='ignore'): db=((abs(w.imag)>0)&(abs(w.imag)<1e-5)&inr).any(1)|(np.nan_to_num(np.diff(r,axis=1),nan=9.)<1e-5).any(1)      # nearly equal roots
        i,j=np.nonzero((w.imag==0)&inr&~db[:,None]); x=w.real[i,j].astype(LD); cc=[z[i] for z in co(LD(l*(l+1)),nl,LD,lf)]
        for _ in range(4): d=((((cc[0]*x+cc[1])*x+cc[2])*x+cc[3])*x+cc[4])/(((4*cc[0]*x+3*cc[1])*x+2*cc[2])*x+cc[3]); x=x-d
        if len(d): last=max(last,float(abs(d).max()))
        k=(abs(x)>lo+1e-9)&(abs(x)<hi-1e-9); G.append(x[k]); lab.append(np.stack([nu[i][k],np.full(int(k.sum()),l)],1))
        for m in np.nonzero(db)[0]:
            nd+=1; z=co(mp.mpf(l*(l+1)),mp.mpf(int(nu[m])),mp.mpf,mp.mpf(lam.numerator)/lam.denominator)
            while z[-1]==0: z.pop()
            for y in mp.polyroots(z,maxsteps=500,extraprec=400):
                if abs(mp.im(y))<mp.mpf(10)**-30 and lo+1e-9<abs(mp.re(y))<hi-1e-9: G.append(np.array([LD(mp.nstr(mp.re(y),25))])); lab.append(np.array([[int(nu[m]),l]]))
    G=np.concatenate(G); lab=np.concatenate(lab).astype(int); o=np.argsort(G,kind='stable'); G=G[o]; lab=lab[o]; g=symbols('g'); near=0; common=[]; lm=Rational(lam.numerator,lam.denominator); span=1; dmin=9.
    def P(nu,l): K=(2-Rational(3,2)*g**2)*l*(l+1); return Poly(K**2-2*K*(3*nu**2*g**2+2*lm*nu*g+2-Rational(3,2)*g**2)+3*g**2*(nu**2-1)*(3*nu**2*g**2+4*lm*nu*g),g)
    while span<len(G):
        i=np.nonzero(G[span:]-G[:-span]<tol)[0]
        if not len(i): break
        for k in i[(lab[i+span,1]-lab[i,1])%2==1]:
            near+=1; dmin=min(dmin,float(G[k+span]-G[k])); a,b=[P(int(t[0]),int(t[1])) for t in (lab[k],lab[k+span])]; e=gcd(a,b)
            if e.degree()>0 and any(abs(float(z)-float(G[k]))<1e-9 for z in map(lambda z: complex(z).real,e.nroots())): common.append((float(G[k]),tuple(map(int,lab[k])),tuple(map(int,lab[k+span]))))
        span+=1
    print('|lambda|=%s, n,n\'<=%d, l,l\'<=%d: %d values of g=h/sqrt3 with (CS) (last Newton step <=%.0e; %d polynomials with nearly equal roots); pairs of different parity closer than %.0e: %d (smallest distance %.1e); common values of h: %d'%(lam,N,LM,len(G),last,nd,tol,near,dmin,len(common)),common[:6])
if __name__=='__main__':
    a=sys.argv[1:]
    if not a or a[0] not in ('throats','den','pairs'): sys.exit(__doc__)
    if a[0]=='pairs': pairs(Fr(a[1]),int(a[2]),int(a[3])); sys.exit()
    print('algebra (exact):',selftest())
    if a[0]=='den':
        from concurrent.futures import ProcessPoolExecutor as PE
        with PE(int(a[2])) as ex: r=list(ex.map(den_job,range(1,int(a[1])+1),chunksize=4))
        h=[z for x,_ in r for z in x]; print('|lambda|=1: %d rational values of |h|/sqrt3 with denominator <=%s and 4/3<H<4; (CS) holds for %d values of h:'%(sum(c for _,c in r),a[1],len(h)))
        for g,c in h: print('   h/B=%s sqrt3, H=%s: (nu,l\')=%s'%(g,3*g*g,c))
        sys.exit()
    N,L,N3,L3,NP=map(int,a[1:]); assert L<=31600; hits,irr=rational_g(N,L,N3,L3)
    print("(P1), (P2): n<=%d, odd l<=%d; (P3): n<=%d, odd l<=%d: %d rational values of |h|/sqrt3 with 4/3<H<4; irrational candidates from (P3): %s"%(N,L,N3,L3,len(hits),irr or 'none'))
    for lam,cs,t in ((Fr(1),cs_all,"all n'"),(Fr(1,2),lambda g: cs_upto(g,Fr(1,2),NP),"n'<=%d"%NP)):
        k=0
        for g in sorted(hits):
            for s in (1,-1):
                c=cs(s*g)
                if lam==1: assert [z for z in c if abs(z[0])<=300]==[z for z in cs_upto(s*g,lam,300) if abs(z[0])<=300]      # the two routines agree
                if c: k+=1; print("   |lambda|=%s: h/B=%s sqrt3, H=%s, B^2/|Lambda|=%s: %s with (CS) (nu,l')=%s"%(lam,s*g,3*g*g,2/(3*g*g-Fr(4,3)),', '.join('%s n=%d l=%d'%z for z in hits[g]),c))
        print("|lambda|=%s, (CS) with %s and all l': %d values of h/B with both conditions"%(lam,t,k))
