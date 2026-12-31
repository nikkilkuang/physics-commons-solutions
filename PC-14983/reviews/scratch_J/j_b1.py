# Own computation of the point of Sigma in the local model (run b), eta=60: nine gap conditions of the proof of Proposition 5, unknown p in R^9 (beta=beta_*+V p).
# usage: j_b1.py jac bits statefile   |  j_b1.py newton bits steps statefile
import sys,json,time,os
from multiprocessing import Pool
from j_model_b import *
ETA=int(os.environ.get('ETA','60'))
def dists(l): 
    e=arb(ETA); return (-e/arb(l[0])).exp(),(-e/arb(l[1])).exp(),(-e/(2*arb(l[1]))).exp(),(-e/(2*arb(l[0]))).exp()
START={"I'I":("S2I'",-1,0),"IS1":("I'I",1,1),"IS2":("MI",-1,2),"I'M'":("S1I'",1,3)}
JOBS=[(k,e) for e in EDGE for k in 'us']+[('D',e) for e in START]
def tos(a,b): return a.str(int(b*0.302)+4,radius=False)
def job(a):
    b,p,k,e=a; setprec(b); M=ModelB().field([arb(v) for v in p])
    if k in 'us': return tos(M.sepsec(e,k),b)
    e0,sg,i=START[e]; ys=M.sepsec(e0,'s'); r=M.O.go(M.sec[e0][0],(ys+sg*dists(M.l)[i]).mid(),1,{e:M.sec[e]}); assert r[0]==e; return tos(r[1],b)
def residual(pool,b,P,eps=None):
    setprec(b); R=pool.map(job,[(b,p,k,e) for p in P for k,e in JOBS],chunksize=1); out=[]; M=ModelB(); x1,x2,y1,z1=dists(M.l)
    for i in range(len(P)):
        v=dict(zip(JOBS,[arb(s).mid() for s in R[i*len(JOBS):(i+1)*len(JOBS)]])); u=lambda e:v['u',e]; s=lambda e:v['s',e]; D=lambda e:abs(v['D',e]-v['u',e]); ep=arb(0) if eps is None else eps
        # prescribed by the proof of Prop. 5: positions of the outgoing separatrix relative to the incoming one
        out.append([(u("S1M")-s("S1M")).mid(),(u("S1I'")-s("S1I'")-z1).mid(),(u("S2I'")-s("S2I'")+x1).mid(),(u("MI")-s("MI")+y1).mid(),(u("I'I")-D("I'I")-s("I'I")-x2).mid(),(u("I'M'")+D("I'M'")-s("I'M'")).mid(),(u("IS1")+D("IS1")-s("IS1")-ep).mid(),(u("IS2")-D("IS2")-s("IS2")).mid(),(u("M'S2")-s("M'S2")).mid()])
    return out
if __name__=='__main__':
    t0=time.time(); mode=sys.argv[1]; b=int(sys.argv[2]); pool=Pool(4)
    if mode=='jac':
        f=sys.argv[3]; st=json.load(open(f)) if os.path.exists(f) else {'p':['0']*9}; setprec(b); p=[arb(v) for v in st['p']]; h=arb(10)**-int(b*0.1)
        P=[[tos(x,b) for x in p]]+[[tos(x+(h if i==k else 0),b) for i,x in enumerate(p)] for k in range(9)]; R=residual(pool,b,P); setprec(b)
        J=flint.arb_mat(9,9,[((R[k+1][i]-R[0][i])/h).mid() for i in range(9) for k in range(9)]); JI=J.inv(); st['JI']=[[tos(JI[i,k].mid(),b) for k in range(9)] for i in range(9)]
        dp=[-sum((JI[i,k]*R[0][k] for k in range(9)),arb(0)) for i in range(9)]; st['p']=[tos((x+y).mid(),b) for x,y in zip(p,dp)]
        print('residual before the step: log10 %.1f'%max(float(abs(x).log())/2.302585 for x in R[0]),' time',round(time.time()-t0,1)); json.dump(st,open(f,'w'))
    else:
        n=int(sys.argv[3]); f=sys.argv[4]; st=json.load(open(f)); setprec(b); p=[arb(v).mid() for v in st['p']]; JI=[[arb(v).mid() for v in r] for r in st['JI']]
        for it in range(n):
            R=residual(pool,b,[[tos(x,b) for x in p]])[0]; setprec(b); print('step',it,'residual log10 %.1f'%max(float(abs(x).log())/2.302585 if x!=0 else -999 for x in R),' time',round(time.time()-t0,1),flush=True)
            p=[(x-sum((JI[i][k]*R[k] for k in range(9)),arb(0))).mid() for i,x in enumerate(p)]
        st['p']=[tos(x,b) for x in p]; json.dump(st,open(f,'w')); print([round(float(x),12) for x in p])
