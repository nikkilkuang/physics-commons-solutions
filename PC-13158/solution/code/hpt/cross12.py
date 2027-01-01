"""second-order sums with the (1,2) operator Phi12 = e^{2ia}-weighted sum of A=[V_{1,2}+V_{-1,-2}]/sqrt2 (spin 2) and Abar=[V_{1,-2}+V_{-1,2}]/sqrt2 (a=0 row, pi/2 diagonal), dimension x+1/x:
   S12: sum |<k|Phi12|j>|^2/(E_k-E_j);  X: sum 2 Re <j|O|k><k|Phi12|j>/(E_k-E_j) with the descendant O of the polarization;  XV (sigma only): V=(4,0) or (0,2) with O (splitting of the two columnar components)
   every quantity as (same,opp): row = same+opp, diagonal = -same+opp.   usage: cross12.py nproc -> data/hpt/cross12.json"""
import os
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from crossb import *
Z0=(0.,0.,0.,0.)
def pfac(k,n):       # (1-s)^k (1+s)^n as mp list
    P=np.polynomial.polynomial; return [mp.mpf(float(c)) for c in P.polymul(P.polypow([1,-1.],k),P.polypow([1,1.],n))]
def tw(b1,b2,bb1,bb2,dL,dR,x):
    """twisted sector: (1/pi) int d^2s/|s|^2 F(+,-)-type product with chiral charges b1 (at 1), b2 (at z) and antichiral bb1,bb2; dL,dR: which of the two operators carries the spin-2 descendant in the chiral / antichiral half"""
    H=halves(0.,b1,b2,x,Z0,nz=40,nw=8,r=.7,tw=True,desc=True); Hb=halves(0.,bb1,bb2,x,Z0,nz=40,nw=8,r=.7,tw=True,desc=True)
    PL,PR=clean(H[dL][0],16,.7),clean(Hb[dR][0],16,.7); e,eb=-b1*b2,-bb1*bb2; n=int(round(e-eb)); assert abs(e-eb-n)<1e-9
    # reference exponent eb for both; extra chiral factor [(1-s)/(1+s)]^{-n}: |n|<=4, multiply by it and use the spare powers of (1-s^2)^8
    L=[complex(float(t)) for t in PL]
    if n:
        P=np.polynomial.polynomial; lin_=[1.,1.] if n>0 else [1.,-1.]; den=[1.,-1.] if n>0 else [1.,1.]; Lr=np.array([float(t) for t in PL]); m=abs(n)
        for _ in range(m): q_,r_=P.polydiv(Lr,den); assert np.max(abs(r_))<1e-7*max(1,np.max(abs(Lr))),('division',r_); Lr=q_
        PL=[mp.mpf(float(t)) for t in P.polymul(Lr,P.polypow(lin_,m))]
    nf=mp.mpf(2)**(-(b1*b1+b2*b2+bb1*bb1+bb2*bb2))/mp.pi; dl=mp.mpf(10)**-8; return nf*(planetw(eb,PL,PR,False) if abs(eb-round(eb))>1e-9 else (planetw(eb+dl,PL,PR,False)+planetw(eb-dl,PL,PR,False))/2)      # integer exponents: limit
def untwc(p,pb,b1,b2,bb1,bb2,dL,dR,x):
    H=halves(p,b1,b2,x,Z0,nz=24,nw=8,r=.6); Hb=halves(pb,bb1,bb2,x,Z0,nz=24,nw=8,r=.6)
    return plane2(b2*b2/2+b2*p,bb2*bb2/2+bb2*pb,b1*b2,bb1*bb2,clean(H[dL][0],8,.6),clean(Hb[dR][0],8,.6))/(4*mp.pi)
def S12(lev,x):
    q=x**.5; o=(0,0)
    if lev=='s':
        same=2*tw(q+1/q,-q-1/q,q-1/q,-q+1/q,o,o,x); opp=2*tw(q+1/q,-q+1/q,q-1/q,-q-1/q,o,o,x); return float(same),float(opp)
    p,pb=charges(lev,q); same=opp=mp.mpf(0)
    for s in (1,-1):
        for sg in (1,-1): b,bb=s*(q+sg/q),s*(q-sg/q); same+=untwc(p,pb,b,-b,bb,-bb,o,o,x)/2
    if lev=='p':
        for sg in (1,-1): opp+=untwc(p,pb,-q+sg/q,-q-sg/q,-q-sg/q,-q+sg/q,o,o,x)/2
    return float(same),float(opp)
def X(lev,x):
    """O with Phi12"""
    q=x**.5; same=opp=mp.mpf(0)
    if lev=='s':
        # charges (+,-) representative; O_R=chi(z) Vbar, O_L=V chibar;  A: (q+1/q,q-1/q), Abar: (q-1/q,q+1/q)
        for dO,b,bb,tgt in (('R',q+1/q,q-1/q,'same'),('L',q+1/q,q-1/q,'opp'),('R',q-1/q,q+1/q,'opp'),('L',q-1/q,q+1/q,'same')):
            v=tw(q,-b,q,-bb,(1,0) if dO=='R' else (0,0),(1,0) if dO=='L' else (0,0),x)+tw(b,-q,bb,-q,(0,1) if dO=='R' else (0,0),(0,1) if dO=='L' else (0,0),x)
            if tgt=='same': same+=v
            else: opp+=v
        return float(same),float(opp)
    # plaquette level: |m=1> -> |m=-1>;  second-order matrix element between the degenerate states
    p,pb=charges(lev,q)
    for s in (1,-1):
        # O charge (s,0), Phi12 charge (-s,-2): chiral -s q-1/q, antichiral -s q+1/q.   nm=2s: s=1 -> (-1,-2): A;  s=-1 -> (1,-2): Abar
        b,bb=-s*q-1/q,-s*q+1/q
        for dO in 'RL':
            v=untwc(p,pb,s*q,b,s*q,bb,(1,0) if dO=='R' else (0,0),(1,0) if dO=='L' else (0,0),x)/2+untwc(p,pb,b,s*q,bb,s*q,(0,1) if dO=='R' else (0,0),(0,1) if dO=='L' else (0,0),x)/2
            if (dO=='R')==(s==1): same+=v
            else: opp+=v
    return float(same),float(opp)
def XV(kind,x):
    """splitting of sigma: V with O (O_R and O_L give equal contributions): coefficient of -g gam in the energy of sigma for O_R alone"""
    q=x**.5; b,bb=(4*q,4*q) if kind=='e' else (1/q,-1/q); return float(tw(b,-q,bb,-q,(0,1),(0,0),x)+tw(q,-b,q,-bb,(1,0),(0,0),x))
def XV12(kind,x):
    """splitting of sigma: V with Phi12 (A alone; Abar gives the same)"""
    q=x**.5; b,bb=(4*q,4*q) if kind=='e' else (1/q,-1/q); o=(0,0); return float(tw(b,-q-1/q,bb,-q+1/q,o,o,x)+tw(q+1/q,-b,q-1/q,-bb,o,o,x))
def job(a):
    k,l,x=a
    return a,{'S':S12,'X':X}[k](l,x) if k in 'SX' else (XV(k[2:],x) if k[:2]=='XV' else XV12(k[1:],x))
if __name__=='__main__':
    import json
    from multiprocessing import Pool
    if sys.argv[1]=='test':
        x=.3; q=x**.5
        # check of the twisted routine against the second-order sum of V and of O
        a=4*q; print('V',float(tw(a,-a,a,-a,(0,0),(0,0),x)),second('s','V',x)); print('O',float(tw(q,-q,q,-q,(1,1),(0,0),x)+tw(q,-q,q,-q,(0,0),(1,1),x)),float(2*tw(q,-q,q,-q,(1,0),(0,1),x)),second('s','O',x))
        for l in ('0','p','t','pl','s'): print('S12',l,S12(l,x))
        for l in ('s','pl'): print('X',l,X(l,x))
        print('XV',XV('e',.18),XV('m',.3)); sys.exit()
    xs=[.112,.12,.128,.136,.145,.155,.165,.175,.185,.2,.215,.23,.2501,.27,.29,.31,.33,.35,.37,.39,.41,.43,.445]; jobs=[('S',l,x) for x in xs for l in ('0','p','t','pl','s')]+[('X',l,x) for x in xs for l in ('s','pl')]+[('XVe','s',x) for x in xs if x<.26]+[('XVm','s',x) for x in xs if x>.24]+[('Ze','s',x) for x in xs if x<.26]+[('Zm','s',x) for x in xs if x>.24]; acc={}
    with Pool(int(sys.argv[1])) as P:
        for (k,l,x),v in P.imap_unordered(job,jobs,chunksize=2): acc.setdefault(x,{'x':x})[k+'_'+l]=v
    json.dump([acc[x] for x in sorted(acc)],open(os.path.dirname(os.path.abspath(__file__))+'/../../data/hpt/cross12.json','w'),indent=0); print('done')
