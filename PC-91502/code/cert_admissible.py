#!/usr/bin/env python3
"""Interval arithmetic (Arb): concrete admissible pairs 0<r<R of [WY] (arXiv:2612.38270v2), so that [WY, Theorem 4.6] and
Theorem B are not empty independently of [WY, Section 5].
For given (d, lambda) and approximate (r,R) the program proves:
  1. (interval Newton) there is exactly one solution of A(r)=A(R), C(r)=C(R) in a box around the approximation; all later
     statements are proved for every point of the final box, hence for this solution;
  2. (2.6): b_n(s) != 0, mu_n(s) != 0 for s=r,R and ALL n>=0 (n<=N1 by evaluation; for n>=s: b_n>0 and d_n>0 on (0,s]);
  3. (2.9): M=-C>R^d;
  4. lambda != 1: (4.6) T_m != 0 for ALL m>=2 (m<=N0 by evaluation, m>N0 with u=1/n in [0,1/N0]), (4.7), (4.8);
     lambda = 1: beta_*>2/rho and sup_{n>=1} |rho gamma_{n+1}/gamma_n| < beta_* (same split);
  5. d=3, lambda>1: condition (H) of Section 7.3: G_{0,n}(s), G_{+,n+1}(s) are not both 0, s=r,R, n>=2 (same split).
Notation of [WY]: (2.10), (4.5).  Tail bound: for n>=s, 0 < n-d_n(s) = s b_{n+1}(s)/b_n(s) <= s^2/(n+1+p), p=d-2.
usage: cert_admissible.py            (list below)
"""
import sys
from flint import arb,ctx
ctx.prec=160; N0=400
def hull(a,b): return arb(a).union(arb(b))
class Rad:
    """all quantities at one radius s (a ball)"""
    def __init__(S,d,lam,s,nmax):
        S.d=d; S.p=p=d-2; S.lam=lam; S.eta=lam-1; S.s=s; h=arb(p)/2; S.b=[None]*(nmax+2)
        J=[s.bessel_j(arb(n)+h) for n in range(-1,nmax+1)]          # J[n+1] = J_{n+p/2}(s) = const(s) b_n(s)
        S.nz=[not J[n+1].contains(0) for n in range(nmax+1)]
        S.dn=[(s*J[n]/J[n+1]-(n+p)) if S.nz[n] else None for n in range(nmax+1)]
        S.mu=[(n+p+lam*S.dn[n]) if S.nz[n] else None for n in range(nmax+1)]
        S.F=1/S.mu[0]; S.X=d*s/S.mu[1]; S.Y0=1-p*S.F; S.Y1=d*s-(d-1)*S.X
        S.A=s.log()-S.F if d==2 else s*(S.F-1); S.C=s**(d-1)*(S.X-s)
        q=arb(1)-hull(0,s*s/(N0*N0)); u=hull(0,arb(1)/N0); S.tail=(q,u)
    def G(S,kind,n):                                                 # n integer, or None for "every n>=N0"
        if n is None: q,u=S.tail; D=S.s*(1+S.p*u+S.lam*q); N=1+S.p*u; one=u; q2=arb(1)
        else: D=S.s*S.mu[n]; N=arb(n+S.p); one=arb(1); q=S.dn[n]; q2=arb(n)
        if kind=='0': return (S.lam*S.s**2*S.F*one-S.eta*S.Y0*q)/D
        if kind=='+': return (S.lam*S.s**2*S.X*one-S.eta*(S.Y1*q+N*S.X))/D
        if kind=='-': return (S.lam*S.s**2*S.X*one-S.eta*(S.Y1*q-q2*S.X))/D
    def dA(S): g=S.G('0',0); return -g if S.d==2 else S.s*g
    def dC(S): return S.s**(S.d-1)*S.G('+',1)
def newton(d,lam,r,R):
    r,R=arb(r),arb(R)
    for _ in range(8):                                              # approximate Newton with midpoints
        a,b=Rad(d,lam,r,1),Rad(d,lam,R,1); f,g=a.A-b.A,a.C-b.C; j=(a.dA(),-b.dA(),a.dC(),-b.dC()); D=j[0]*j[3]-j[1]*j[2]
        r,R=(r-(j[3]*f-j[1]*g)/D).mid(),(R-(-j[2]*f+j[0]*g)/D).mid()
    rad=arb(0,1e-20); a,b=Rad(d,lam,r,1),Rad(d,lam,R,1); f,g=a.A-b.A,a.C-b.C
    Br,BR=r+rad,R+rad; a,b=Rad(d,lam,Br,1),Rad(d,lam,BR,1); j=(a.dA(),-b.dA(),a.dC(),-b.dC()); D=j[0]*j[3]-j[1]*j[2]
    assert not D.contains(0)
    nr,nR=r-(j[3]*f-j[1]*g)/D,R-(-j[2]*f+j[0]*g)/D
    assert Br.contains_interior(nr) and BR.contains_interior(nR),'Newton inclusion failed'
    return nr,nR
nzq=lambda x: not x.contains(0)
def certify(d,lam,r,R):
    lam=arb(lam); r,R=newton(d,lam,r,R); a,b=Rad(d,lam,r,N0+1),Rad(d,lam,R,N0+1); rho=r/R; p=d-2; bad=[]
    for S,nm in ((a,'r'),(b,'R')):
        n1=int(float(S.s))+2
        for n in range(0,n1+1):
            if not S.nz[n]: bad.append('b_%d(%s)'%(n,nm))
            elif not nzq(S.mu[n]): bad.append('mu_%d(%s)'%(n,nm))
        assert N0>4*float(S.s)
    M=-b.C
    if not M>R**d: bad.append('M>R^d')
    info={}
    if lam==1:
        bet=rho**(1-d)/(a.F/b.F)**2
        if not bet>2/rho: bad.append('beta*>2/rho')
        gam=lambda n: (b.mu[n]*r)/(a.mu[n]*R)                       # B_n(s)=s/mu_n(s)
        sup=max((float(abs(rho*gam(n+1)/gam(n)).upper()) for n in range(1,N0)))
        if not all(abs(rho*gam(n+1)/gam(n))<bet for n in range(1,N0)): bad.append('(4.11)')
        ma=lambda S: (1+p*S.tail[1]+S.tail[0])                      # mu_n/n for n>=N0
        t=rho*(ma(b)/ma(a))*(ma(a)/ma(b))*(1+hull(0,arb(1)/N0))/(1+hull(0,arb(1)/N0))
        if not abs(t)<bet: bad.append('(4.11) tail')
        info=dict(beta=float(bet.mid()),two_over_rho=float((2/rho).mid()),sup=sup)
    else:
        T=lambda m:(rho*b.G('-',m-1 if m else None)*a.G('0',m)-a.G('-',m-1 if m else None)*b.G('0',m))
        vals=[T(m) for m in range(2,N0+1)]
        for m,v in enumerate(vals,2):
            if not nzq(v): bad.append('T_%d'%m)
        if not nzq(T(None)): bad.append('T tail')
        for S,n,nm in ((b,0,'G00(R)'),(b,1,'G01(R)'),(b,2,'G02(R)'),(a,2,'G02(r)')):
            if not nzq(S.G('0',n)): bad.append(nm)
        low=b.G('+',1)*a.G('0',0)/rho-a.G('+',1)*b.G('0',0)
        if not nzq(low): bad.append('(4.8)')
        k=min(range(len(vals)),key=lambda i:abs(float(vals[i].mid()))); info=dict(minT=float(vals[k].mid()),at=k+2,low=float(low.mid()))
        if d==3 and lam>1:
            for S,nm in ((a,'r'),(b,'R')):
                for n in range(2,N0):
                    if not (nzq(S.G('0',n)) or nzq(S.G('+',n+1))): bad.append('(H) n=%d %s'%(n,nm))
                if not nzq(S.G('0',None)): bad.append('(H) tail '+nm)
    return r,R,M,bad,info
LIST=[(2,'0.25',3.2686857,6.7876568),(2,'0.25',3.1871481,10.0244346),(2,'0.5',2.9060882,6.7907648),(2,'0.5',2.8134194,10.0510485),
      (2,'1',2.5191118,6.8795265),(2,'1',2.4546348,10.1048731),(2,'1',5.6757693,10.0085183),(2,'2',2.2259833,6.9505618),(2,'2',2.6147208,3.4128511),(2,'4',2.1682479,3.7019545),(2,'4',5.4178814,10.1338718),
      (3,'0.25',4.0550124,7.6081163),(3,'0.25',4.0038253,10.8446858),(3,'0.5',3.6883422,7.5877382),(3,'0.5',3.6249524,10.8431446),
      (3,'1',3.2122172,7.6350079),(3,'1',3.1651739,10.8668446),(3,'1',6.3992296,10.7766207),(3,'2',2.779733,7.684795),(3,'2',3.0953694,4.1783541),(3,'4',2.5732037,4.404884),(3,'4',2.4770344,7.7084426)]
if __name__=='__main__':
    nok=0
    for d,lam,r,R in LIST:
        r,R,M,bad,info=certify(d,lam,r,R); nok+=not bad
        print('d=%d lambda=%-5s r=%s R=%s M=%s %s  %s'%(d,lam,r.str(12,radius=False),R.str(12,radius=False),M.str(8,radius=False),'ADMISSIBLE' if not bad else 'not certified: '+', '.join(bad),
              ' '.join('%s=%.6g'%(k,v) for k,v in info.items())),flush=True)
    print('certified admissible: %d of %d pairs'%(nok,len(LIST)))
