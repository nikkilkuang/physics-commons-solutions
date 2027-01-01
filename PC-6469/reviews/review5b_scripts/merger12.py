"""All 24 merger fits at Omega2=1.2 (and 1.1, 1.0, 0) with accept/reject reason; then the same model with the constraint kappa*>=0 enforced (r* restricted)."""
import sys,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'reviews/review5b_scripts/work/solution/code'); import numpy as np, limit_table as lt
from scipy.optimize import least_squares
pi=np.pi
def mem(r,sg,O2):
    d=(1+r*r)**2-4*O2*O2*r*r
    if d<0 or (O2==0 and sg<0): return None
    b=2*O2*r*r/((1+r*r)+sg*np.sqrt(d)); X=1-b*b; q=r*r+b*b
    return (r+r*(1+r*r)/q-1/r,pi*q*(1-r*r)**2/(16*r*r*X),pi*pi*q*(1-r*r)/(4*r*X)) if b<1 else None
def scan(O2,L,n,p):
    """for every allowed r* (kappa*>=0, below the coldest string) the best C (and p): rms as a function of kappa*"""
    k=np.array([r['kap'] for r in L[:n]]); f=np.array([r['fI'] for r in L[:n]]); S=np.array([r['Se'] for r in L[:n]]); out=[]
    for sg in (1,-1):
        for r0 in np.linspace(.3,.62,161):
            m=mem(r0,sg,O2)
            if m is None or not 0<=m[0]<k[0]: continue
            x=k-m[0]
            def res(z): P=p or z[1]; C=np.exp(z[0]); return np.r_[(m[1]-m[2]*x/(2*pi)+C*x**P)/f-1,(m[2]-2*pi*C*P*x**(P-1))/S-1]
            s=min((least_squares(res,[c0]+([] if p else [1.8]),bounds=([-12]+([] if p else [1.05]),[5]+([] if p else [3.5]))) for c0 in (-3.,-1.,0.)),key=lambda s:s.cost); out.append((np.sqrt(s.cost/n),m[0],r0,2*r0/(1+r0*r0),sg,p or s.x[1]))
    return sorted(out)
for O2 in (1.2,):
    L=lt.line(O2); M=L[:1]
    for r in L[1:]:
        if r['kap']>1.02*M[-1]['kap']: M.append(r)
    print('Omega2',O2,'coldest kappas all',[round(r['kap'],4) for r in L[:8]],' 2%% apart',[round(r['kap'],4) for r in M[:8]])
    for nm,A in (('all',L),('2%',M)):
        for n in (4,6,8):
            for p in (1.5,1.75,2.,None):
                v=lt.merger(O2,A,n,p); ok=0<v[0]<L[0]['kap'] and v[3]<1.5e-2; q=scan(O2,A,n,p); b=q[0]; g=[t for t in q if t[0]<1.5*b[0]+1e-4]
                print('  %-3s n=%d p=%-4s: kappa* %7.3f r* %.3f ratio %.3f rms %.1e %s || kappa*>=0 enforced: best kappa* %.3f ratio %.3f rms %.1e p %.2f; within 1.5 x best rms: kappa* %.3f..%.3f ratio %.3f..%.3f'%(nm,n,p or 'free',v[0],v[1],v[2],v[3],'USED   ' if ok else 'DROPPED',b[1],b[3],b[0],b[5],min(t[1] for t in g),max(t[1] for t in g),min(t[3] for t in g),max(t[3] for t in g)),flush=True)
