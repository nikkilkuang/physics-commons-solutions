# Independent model of run (b): field v* + sum beta_k N_k + d R1 + d^2 R2 rebuilt from its definition in the text (6.4, item 3), compared with P0,Q0 stored in local_....json
import json
from j_model_a import *
class ModelB(ModelA):
    def __init__(s,fn='solution/code/local_0.05_0.1_1.5_1_1.7.json'):
        s.D=D=json.load(open(fn)); c=[float(v) for v in D['c']]; l=[float(v) for v in D['l']]; d=float(D['d'])
        s.c=[fmpq(-1),fmpq(3,10),fmpq(14,10)]; s.lq=[fmpq(3,2),fmpq(1),fmpq(17,10)]; s.l=s.lq
        # v* from (0.1) with exact rationals
        f=[{(0,1):fmpq(1),(2,0):-ci} for ci in s.c]; P={};Q={}
        for i in range(3):
            j,k=[m for m in range(3) if m!=i]; pr=pmul(f[j],f[k])
            for k_,v in pr.items(): P[k_]=P.get(k_,0)+s.lq[i]*v; k2=(k_[0]+1,k_[1]); Q[k2]=Q.get(k2,0)+2*s.c[i]*s.lq[i]*v
        t=lambda a:fmpq(a,10)
        R1=({(5,0):t(7),(3,1):t(-11),(1,2):t(9)},{(6,0):t(-8),(4,1):t(6),(2,2):t(12),(0,3):t(-7)}); R2=({(6,0):t(-5),(2,2):t(4),(0,3):t(8)},{(7,0):t(9),(3,2):t(5),(1,3):t(-6)})
        dq=fmpq(1,20)
        for R,w in ((R1,dq),(R2,dq*dq)):
            for k_,v in R[0].items(): P[k_]=P.get(k_,0)+w*v
            for k_,v in R[1].items(): Q[k_]=Q.get(k_,0)+w*v
        key=lambda u:tuple(int(a) for a in u.split(','))
        s.exactP,s.exactQ=P,Q; s.stP={key(k):v for k,v in D['P0'].items()}; s.stQ={key(k):v for k,v in D['Q0'].items()}
        s.devP=max(abs(float(P.get(k,0).p)/float(P.get(k,fmpq(1)).q)-s.stP.get(k,0)) for k in set(P)|set(s.stP) ); s.devQ=max(abs(float(Q.get(k,fmpq(0)).p)/float(Q.get(k,fmpq(1)).q)-s.stQ.get(k,0)) for k in set(Q)|set(s.stQ))
        s.MX=[tuple(m) for m in D['MX']]; s.MY=[tuple(m) for m in D['MY']]
        s.xv={v:arb(a[0]) for v,a in D['vertices'].items()}; s.yv={v:arb(a[1]) for v,a in D['vertices'].items()}; s.sec={e:tuple(arb(v) for v in D['sections'][e][:3]) for e in EDGE}
    def beta(s,p): return [arb(b)+sum((arb(v)*q for v,q in zip(row,p)),arb(0)) for b,row in zip(s.D['beta'],s.D['V'])]
    def field(s,p):
        P={k:arb(v) for k,v in s.stP.items()}; Q={k:arb(v) for k,v in s.stQ.items()}; be=s.beta(p)     # the stored doubles define the field exactly
        for m,b in zip(s.MX,be): P[m]=P.get(m,arb(0))+b
        for m,b in zip(s.MY,be[len(s.MX):]): Q[m]=Q.get(m,arb(0))+b
        s.F=Field({k:v.mid() for k,v in P.items()},{k:v.mid() for k,v in Q.items()}); s.S={v:saddle(s.F,s.xv[v],s.yv[v]) for v in s.xv}; s.O=Orbit(s.F); return s
