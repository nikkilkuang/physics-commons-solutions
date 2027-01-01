#!/usr/bin/env python3
"""Part M: single members of the family at real g=Gamma(0).  For the four horizons of Theorem B2 (g=0.28, 0.30, 0.32, 0.35) and the orders n=n1..n2 the ten equations (M5) have no odd solution
that is regular at the pole (n=1: only the tilt); so all odd modes of these orders are gauge modes.  Ball arithmetic.
usage: python3 thmM_members.py NPROC n1 n2 [G ...]        G: decimal numbers, default 0.28 0.30 0.32 0.35     (needs thmM_ball.py, thmM_family.py, thmM_orders.py, thmM_matrices.py, thmM_discs.json)
For every G:
  1. certificate for the solution at g=G with 12 pieces, as for g_c in thmM_ball.py (starting values from the polynomials of the disc that contains G);
  2. its values at the nodes of the 7 pieces of thmM_family.py lie in the uniqueness box of that disc: it is the member G of the family (as `thmM_family.py link`), hence, by `thmM_family.py members`, the solution of Theorem B2;
  3. the matching matrices of thmM_orders.py for the orders n1..n2 with this solution instead of that at g_c; Taylor orders 130 for n<=30, 160 for n<=45, 200 for n>45; the box of the certificate is 10^-60 (g_c: 10^-30), because the influence of the uncertainty of the parameters on the matching matrix grows exponentially with n, at real g faster than at g_c; precision 320 bits."""
if not __debug__: raise SystemExit('the assert statements of this program are part of the proof: do not run it with python -O')
import os
os.environ['PREC']=os.environ.get('PREC_MEMBERS','320')
import sys,time,json
from multiprocessing import Pool
import thmM_orders as O, thmM_ball as T, thmM_family as Fam          # thmM_orders reduces the radii T.RHO; the certificate uses those of thmM_ball
from thmM_ball import *
R_CERT=dict(c=300,m=120,p=250); R_ORD=dict(c=200,m=100,p=200); PASSES=((1,30,130),(31,45,160),(46,10**6,200))     # radii (units 1/1000); (first n, last n, Taylor orders)
def newton(p,g,digits):
    """chord iteration (not rigorous) with the approximate inverse of a Jacobian of about 20 digits; the accuracy of G is increased step by step"""
    J=evalG(p,g,orders(20))[1]; n=len(p); A=acb_mat([[mid(x) for x in q] for q in J]).inv(); A=acb_mat([[mid(A[i,j]) for j in range(n)] for i in range(n)]); d=24
    for it in range(12):
        v=evalG(p,g,orders(d),False)[0]; m=mx([abs(mid(x)) for x in v]); dx=A*acb_mat([[mid(x)] for x in v]); p=[mid(x-dx[i,0]) for i,x in enumerate(p)]
        if m<10.0**(6-digits): return p
        d=min(digits,max(24,int(-1.6*math.log10(m))+10))
    raise ValueError('no convergence')
def certificate(gs):
    """step 1 and 2 (one process); returns the parameters as exact midpoints and the radius of the box"""
    t=time.time(); ctx.prec=int(os.environ['PREC']); T.RHO.update(R_CERT); g=acb(arb(fmpq(*frac(gs)))); D=json.load(open(os.path.join(HERE,'thmM_discs.json')))
    a=int(round(float(gs)*1e4)); d=min((d for d in D if d['b']==0 and d['ok']),key=lambda d: abs(d['a']-a)); v=Fam.values(d,g); assert v is not None; v=[mid(z) for z in v]
    NN=orders(72); p=start(v[:4]+v[-4:],g,NN); p=newton(p,g,72); r0=1e-60; kap,w,b=certify(p,g,r0,NN,orders(12)); ok=bool(kap<1 and b<=r0)
    r=arb(0,r0); q0=[acb(z.real+r,z.imag+r) for z in p]; geo=pieces(); k=len(geo)-2; NL=[n+10 for n in orders(30)]; q=list(q0[:4])
    for X in Fam.NODES:
        i=min((abs(X-c)/r_ if kd!='p' else 9,i) for i,(kd,c,y,r_) in enumerate(geo))[1]; kd,c,y,r_=geo[i]; assert abs(X-c)<=y; q+=[u.v.at(arb(X-c)/1000) for u in rigorous(kd,params(kd,[Du(q0[j]) for j in index(k,i)],Du(g)),NL[i],arb(r_)/1000)[0]]
    same,dist=Fam.inside(q+q0[-4:],d,g); ex=lambda z: tuple(int(t_) for t_ in z.man_exp()); T.RHO.update(R_ORD)
    return dict(gs=gs,ok=bool(ok and same),r=r0,p=[(ex(z.real.mid()),ex(z.imag.mid())) for z in p],txt='kappa=%.1e, distance of the zero <= %.1e w_j, box %.0e: %s;  member %s of the family: %s (distance %.1e, r=%.0e)'%(kap,b,r0,'CERTIFIED' if ok else 'FAILED',gs,same,dist if dist is not None else -1,Fam.RB),time=time.time()-t)
def frac(gs):
    a,b=gs.split('.'); return int(a+b),10**len(b)
def load(C):
    assert C['ok']; f=lambda a: arb(a[0])*arb(2)**a[1]; r=arb(0,C['r']); return acb(arb(fmpq(*frac(C['gs'])))),[acb(f(z[0])+r,f(z[1])+r) for z in C['p']]
def ser_job(q):
    C,i,nb=q; T.RHO.update(R_ORD); g,p=load(C); S=O.series(i,p,g,nb); m=lambda L_: [[[O.sb(M[a,b]) if not M[a,b]==0 else None for b in range(10)] for a in range(10)] for M in L_]; h=lambda X: [[O.sb(z) for z in r] for r in X]
    return dict(kind=S['kind'],rho=O.sb(S['rho']),M1=m(S['M1']),M0=[m(x) for x in S['M0']],n1=h(S['n1']),n0=[h(x) for x in S['n0']])
if __name__=='__main__':
    np_,n1,n2=[int(z) for z in sys.argv[1:4]]; GS=sys.argv[4:] or ['0.28','0.30','0.32','0.35']; t=time.time(); good=True
    with Pool(min(np_,len(GS))) as pool: CS=pool.map(certificate,GS,1)
    for C in CS: print('Gamma(0)=%s: %s  %.0f s'%(C['gs'],C['txt'],C['time']),flush=True)
    for C in CS:
        if not C['ok']: good=False; continue
        bad=[]; te=time.time()
        for a,b,nb in PASSES:
            a,b=max(a,n1),min(b,n2)
            if a>b: continue
            with Pool(np_) as pool: O.SER=[O.unser(q) for q in pool.map(ser_job,[(C,i,nb) for i in range(NMID+2)],1)]
            O.NB=nb
            with Pool(np_) as pool:                        # the processes inherit O.SER and O.NB
                for q in pool.imap(O.order,range(a,b+1),1):
                    if not q[1]: bad.append(q[0])
                    print('Gamma(0)=%s n=%d %s  %s  %.0f s'%(C['gs'],q[0],'OK' if q[1] else 'NOT DECIDED',q[2],q[3]),flush=True)
        good&=not bad; print('Gamma(0)=%s, ORDERS n=%d..%d: %s'%(C['gs'],n1,n2,'no odd regular solution (n=1: only the tilt)' if not bad else 'NOT DECIDED for %s'%bad),round(time.time()-te),'s',flush=True)
    print('MEMBERS, ORDERS n=%d..%d:'%(n1,n2),'ALL EXCLUDED' if good else 'NOT DECIDED',round(time.time()-t),'s')
