#!/usr/bin/env python3
"""Corollary F9: type I, units B=1.  For n0=1..NMAX the smallest H>4/3 for which one of the conditions (C3), (CS0) holds with some n<=n0, for either sign of h,
and eps(n0)=|Lambda|/B^2=(H-4/3)/2 there, rounded down.  Below this value a smooth solution agrees with extremal BTZ x S^2 up to order n0 at the horizon.
  thmF_finite_order.py LAM NMAX      e.g.  1 4 ; 0 4
(P1), (P2) are solved exactly; (P3) is a polynomial in H, (CS) one in h: real roots of the exact polynomials with 50 digits (mpmath).  Every real root found is inserted into the polynomial again.
For H<=2 one has K=(2-H/2)l(l+1)>=l(l+1), so only finitely many l matter: for l>LBOUND(n) the leading term K^2 (or K) exceeds the sum of all other terms (checked)."""
import sys, math, sympy as sp, mpmath as mp
mp.mp.dps=50; R=sp.Rational; H,h=sp.symbols('H h'); LO=mp.mpf(4)/3; TOL=mp.mpf(10)**-20
def real_roots(p,var):
    c=[mp.mpf(sp.N(z,50)) for z in sp.Poly(sp.expand(p),var).all_coeffs()]
    while c and abs(c[0])<mp.mpf(10)**-40: c=c[1:]
    r=[mp.re(z) for z in mp.polyroots(c,maxsteps=1000,extraprec=600) if abs(mp.im(z))<mp.mpf(10)**-15*(1+abs(z))] if len(c)>1 else []
    for z in r: assert abs(mp.polyval(c,z))<mp.mpf(10)**-20*mp.polyval([abs(k) for k in c],abs(z)+1),'root not accurate'
    return r
def q(y,H_,Y,mu): K=(2-H_/2)*Y; return K**2-2*K*(y**2+mu*y+2-H_/2)+(y**2-H_)*(y**2+2*mu*y)
def lbound(n,mu):
    """for l>=this and 4/3<=H<=2: K>s+..., i.e. no condition can hold.  y^2<=2(n+1)^2=:a, |mu y|<=|mu| sqrt(a)=:b, s<=a; 2-H/2 in [1,4/3]"""
    a=2*(n+1)**2; b=abs(float(sp.N(mu)))*math.sqrt(a); l=1
    while True:
        Y=l*(l+1); K=Y                                   # smallest possible K; all bounds below are increasing in K once they hold
        if K>2*(n+1)*(n+2) and K*K>2*K*(a+b+R(4,3))+(a+2)*(a+2*b) and K*K>2*a*K+R(10,3)*a+R(8,3)*K: return l
        l+=1
def main(lam,nmax):
    mu=2*lam/sp.sqrt(3); best=None
    for n in range(1,nmax+1):
        for l in range(1,lbound(n,mu)+1):
            Y=l*(l+1); K=(2-H/2)*Y; s=H*n*(n+1); c=[]
            for nm,m in (('P1',n*(n-1)),('P2',(n+1)*(n+2))): z=R(2*Y)/(m+R(Y,2)); c.append((mp.mpf(z.p)/z.q,nm))
            c+=[(z,'P3') for z in real_roots((s-K)**2-(H+R(4,3))*s-(4-H)*K,H)]
            for y in (h*n,-h*(n+1)): c+=[(z*z,'CS, h%s0'%('>' if z>0 else '<')) for z in real_roots(q(y,h*h,Y,mu),h)]
            for z,nm in c:
                if LO+TOL<z<=2 and (best is None or z<best[0]): best=(z,nm,n,l)
        for m in (n,n+1):                             # (CS0): h n=-2mu, h(n+1)=2mu
            z=mp.mpf(sp.N(4*mu**2/m**2,50))
            if LO+TOL<z<=2 and (best is None or z<best[0]): best=(z,'CS0',n,0)
        eps=(best[0]-LO)/2; print('lambda=%s n0=%d: l<=%d examined; smallest H>4/3: %s, condition (%s) with n=%d, l=%d;  eps=%s'%(lam,n,lbound(n,mu),mp.nstr(best[0],12),best[1],best[2],best[3],mp.nstr(mp.floor(eps*10**4)/10**4,4)),flush=True)
if __name__=='__main__': main(sp.nsimplify(sys.argv[1]),int(sys.argv[2]))
