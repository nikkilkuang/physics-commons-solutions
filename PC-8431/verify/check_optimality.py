#!/usr/bin/env python3
"""Remark 1 (optimality): in the Chen-Teo family (arXiv:0808.0587, eqs. (lens_condition2), (conical_condition2), Range I) with n=p fixed, c fixed, b->1:
p c_-c_+ = n/m -> 1, p R_-R_+/(8M/3pi) -> 1, R_-R_+/(c_-c_+ 8M/3pi) -> 1.   So no constant in (a),(b),(c) can be improved, for any p>=1.
Part 1: exact algebra + limit (sympy).  Part 2: the exact metric (class CT of check_exact_metrics.py) at n=1,2,3,7 and 1-b=10^-2..10^-12.
Part 3: for the same members lambda_ij>0 (no closed timelike curves in the torus directions) on a grid of the exterior -1<x<1, -1/c<y<-1 that is refined towards all four edges."""
import sympy as sp, mpmath as mp
from check_exact_metrics import CT
bad=0
a,b,c,be,de=sp.symbols('a b c beta delta',positive=True)
n=2*a*((1-b)*c+a**2*(b-c))/((1-b-a**2*(1+b))*(1-c)); m2=(1-a**2)**2*(1-b)**3*(1+c)**2/((1-b-a**2*(1+b))**2*(1+b)*(1-c)**2)
sub={b:1-be}; A2=be*(1-de)/(2-be)                       # a^2(1+b)=beta(1-delta), 1-b=beta, 0<delta<1 is Range I
br=c+(1-de)*(1-be-c)/(2-be)
e1=sp.simplify((n**2).subs(sub).subs(a,sp.sqrt(A2))-(2*sp.sqrt(A2)*br/(de*(1-c)))**2); e2=sp.simplify((n**2/m2).subs(sub).subs(a,sp.sqrt(A2))-4*(1-de)*br**2/((1-A2)**2*(1+c)**2))
lim=sp.simplify((4*(1-de)*br**2/((1-A2)**2*(1+c)**2)).subs({de:0,be:0}))
print('n = 2a[c+(1-delta)(b-c)/(2-beta)]/(delta(1-c)):',e1==0,'| (n/m)^2 = 4(1-delta)[..]^2/((1-a^2)^2(1+c)^2):',e2==0,'| value at beta=delta=0:',lim); bad+=not(e1==0 and e2==0 and lim==1)
print('  n=p fixed, beta->0: a~sqrt(beta/2)->0 and delta~a(1+c)/(p(1-c))->0, hence n/m->1')
mp.mp.dps=120                                           # the poles are approached to 1e-40 and 1e-50: for b->1 the metric varies on very short scales in x
def solve_delta(p,b,c):
    B=1-b; f=lambda d:2*mp.sqrt(B*(1-d)/(2-B))*(c+(1-d)*(b-c)/(2-B))/(d*(1-c))-p
    lo,hi=mp.mpf(10)**(-60),1-mp.mpf(10)**(-60)
    if f(lo)<0 or f(hi)>0: return None
    for _ in range(420):
        mid=mp.sqrt(lo*hi); lo,hi=(mid,hi) if f(mid)>0 else (lo,mid)
    return lo
print('p, c, 1-b | p c_-c_+ | p R_-R_+/(8M/3pi) | R_-R_+/(c_-c_+ 8M/3pi) | J^2/(32M^3/27pi)')
for p,c_ in ((1,'.3'),(2,'.3'),(3,'.6'),(7,'.1')):
    for k in (2,4,8,12):
        c1=mp.mpf(c_); B=mp.mpf(10)**(-k); d=solve_delta(p,1-B,c1); a1=mp.sqrt(B*(1-d)/(2-B)); q=CT(a1,1-B,c1); mu2=4*q.M/(3*mp.pi)
        def rr(e): gm=q.gxy(-1+e,-1/c1+e*e); gp=q.gxy(1-e,-1/c1+e*e); return mp.sqrt(gm[1,1]*gp[1,1])
        RR=rr(mp.mpf(10)**(-50)); conv=abs(rr(mp.mpf(10)**(-40))/RR-1); cp=1/q.m
        if conv>1e-20: bad+=1; print('  FAILED: pole limit not converged',mp.nstr(conv,3))
        r1,r2,r3=q.n/q.m,q.n*RR/(2*mu2),RR/(2*mu2*cp); J2=sum(j*j for j in q.J)/(32*q.M**3/(27*mp.pi))
        if abs(q.n-p)>1e-50 or r1>1 or r2>1 or r3<1: bad+=1; print('  FAILED')
        print('  p=%d c=%s 1-b=1e-%-2d | %s | %s | %s | %s'%(p,c_,k,mp.nstr(r1,12),mp.nstr(r2,12),mp.nstr(r3,12),mp.nstr(J2,8)))
    if abs(1-r1)>1e-4: bad+=1
def positive(a_):                                         # number of grid points where lambda_ij is not positive definite
    p,c_,k=a_; mp.mp.dps=60; c1=mp.mpf(c_); B=mp.mpf(10)**(-k); d=solve_delta(p,1-B,c1); a1=mp.sqrt(B*(1-d)/(2-B)); q=CT(a1,1-B,c1); N=21
    t=[mp.mpf(10)**(-mp.mpf(j)*mp.mpf('.7'))/2 for j in range(N)]; t=sorted(set(t+[1-u for u in t])); bad_=0; n_=0
    for u in t:
        for w in t:
            g=q.gxy(-1+2*u,-1-(1/c1-1)*w); n_+=1; bad_+=not(g[1,1]>0 and g[2,2]>0 and g[1,1]*g[2,2]-g[1,2]**2>0)
    return bad_,n_
if __name__=='__main__':
    from multiprocessing import Pool
    jobs=[(p,c_,k) for p,c_ in ((1,'.3'),(2,'.3'),(3,'.6'),(7,'.1')) for k in (2,4,8,12)]
    with Pool(6) as pool: r=pool.map(positive,jobs,chunksize=1)
    print('3. lambda_ij positive definite at all grid points (distance to the edges down to 1e-14):',all(t[0]==0 for t in r),'| points',sum(t[1] for t in r)); bad+=sum(t[0]>0 for t in r)
    print('failures',bad)
