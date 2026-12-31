# as honest_run.py, but with many turns; convergence test: the levels must keep growing with ratio -> lambda(gamma)
import random, math, sys, mpmath as mp
from multiprocessing import Pool
from honest import *
from honest_run import sample_l
def levels(m,turns):
    g=[('I','S1'),('S1','M'),('M','I'),('I','S2'),('S2',"I'"),("I'",'I')]
    gp=[('S2',"I'"),("M'",'S2'),("I'","M'"),('S1',"I'"),('I','S1'),("I'",'I')]
    yE=m.fwd(('S2',"I'"),m.u[('S2',"I'")])[1]
    o=m.orbit(('I','S1'),m.u[('I','S1')],6*turns)
    okw=len(o)==6*turns+1 and all(o[k][0]==g[k%6] for k in range(len(o)))
    L=[float(-m.l[1]*mp.log(abs(o[k][1]-yE))) for k in range(5,len(o),6)] if okw else None
    o=m.orbit(('S2',"I'"),mp.mpf(0),6*turns,-1)
    okp=len(o)==6*turns+1 and all(o[k][0]==gp[k%6] for k in range(len(o)))
    Lp=[float(-m.l[1]*mp.log(abs(o[k][1]-yE))) for k in range(5,len(o),6)] if okp else None
    return L,Lp
def pred(l,eta,kap,turns):
    # piecewise linear recursion of the paper with E=0 : level on I'->I at each turn (start w at level eta on I->S1)
    l1,l2,l3=l
    out=[]; d=eta
    for _ in range(turns):
        g=kap*eta+(l3/l2)*(d-kap*eta)     # after I (outer) and S2
        b=eta+(l2/l1)*(g-eta) if g>=eta else g
        out.append(b)
        d=eta+(l3/l2)*(b-eta)             # after I (f12), S1, M
    return out
def job(a):
    seed,mode,turns=a
    rng=random.Random(1000+seed); l,mg=sample_l(rng,mode); C=rng.choice([2,5]); th=0.02*mg
    theta={v:rng.uniform(-th,th) for v in INL}; K=rnd_K(rng,C); kap=0.5
    eta=min(1500.0, 40*(1+math.log(C))/mg) if mode=='edge' else 60*(1+math.log(C))/mg*0.2+60
    P=pred(l,eta,kap,turns); Pp=pred((l[2],l[1],l[0]),eta,kap,turns)
    top=max(P[-1],Pp[-1])*max(l)/min(l)*3
    if top/2.3>60000: return seed,l,mg,None
    mp.mp.dps=int(top/2.3+200)
    m=Model(l,theta,K,mp.mpf(eta),mp.mpf(kap))
    L,Lp=levels(m,turns)
    return seed,l,mg,eta,L,P,Lp,Pp
if __name__=='__main__':
    mode=sys.argv[1]; n=int(sys.argv[2]); turns=int(sys.argv[3])
    with Pool(90) as p: R=p.map(job,[(s,mode,turns) for s in range(n)],chunksize=1)
    sk=[r for r in R if r[3] is None]; R=[r for r in R if r[3] is not None]
    bad=[r for r in R if r[4] is None or r[6] is None]
    inc=[all(b>a for a,b in zip([r[3]]+r[4],r[4])) and all(b>a for a,b in zip([r[3]]+r[6],r[6])) for r in R if r not in bad]
    print(mode,'n',n,'skipped (too large numbers)',len(sk),'computed',len(R),'itinerary failures',len(bad),' levels strictly increasing for both w and w\' in',sum(inc))
    # deviation from the piecewise linear prediction
    dv=[max(abs(x-y)/(y) for x,y in zip(r[4]+r[6],r[5]+r[7])) for r in R if r not in bad]
    dv.sort(); print('  max relative deviation of the levels from the paper\'s piecewise linear recursion: median %.3f max %.3f'%(dv[len(dv)//2],dv[-1]))
    for r in R[:3]: print('  l=(%.3f,%.3f,%.3f) margin %.3f eta %.0f'%(*r[1],r[2],r[3]),'w:',[round(t) for t in r[4]],'pred',[round(t) for t in r[5]]," w':",[round(t) for t in r[6]],'pred',[round(t) for t in r[7]])
