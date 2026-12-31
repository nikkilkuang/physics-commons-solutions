# one-parameter subfamily of D (g1=..=g4=0) through alpha_0 in Sigma ; splitting e of the connection E ; both sparkling sequences
import numpy as np, sys, os
os.environ.setdefault('NUMBA_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
from multiprocessing import Pool
from skel import *; from solve import *
def targets_e(sol,al,x1,x2,y1,z1,e):
    gp,tg,par,V,D=targets(sol,al,x1,x2,y1,z1)
    tg[AI[('I','S1')]]+=e      # W^s(S1) lies at distance e from W^u(S2) on the side of int gamma if e>0
    return gp,tg,par,V,D
def solve_e(sol,x1,x2,y1,z1,e,al,J,itmax=14):
    best=None; Jp=np.linalg.pinv(J)
    for it in range(itmax):
        gp,tg,par,V,D=targets_e(sol,al,x1,x2,y1,z1,e)
        r=gp-tg; m=np.abs(r).max()
        if not np.isfinite(m): return best
        if best is None or m<best[4]: best=(al,par,V,D,m)
        elif it>4: break
        if m<3e-16: break
        al=al-Jp@r
    return best
def route(S,par,V,name,kind,arrow,sgn,m=40):
    pt=np.array((S.secx[AI[arrow]],S.secy[AI[arrow]]))
    z,mu=S.manifold(V[name],par,kind,pt)
    o=np.zeros((m,4));f=np.zeros(4)
    n=flow_events(z[0],z[1],par,sgn,S.secx,S.secy-S.win,S.secy+S.win,m,6000,5.0,o,f)
    return [ARROWS[int(o[i,0])] for i in range(n)],o[:n,1],f
def setup(eta,l=(2,1,2.2),c=(-1,0,1),X=0.05,kap=0.5,s=0.15):
    S=Skel(list(c),list(l),s,s); sol=Solver(S)
    x1=X*np.exp(-eta/l[0]);x2=X*np.exp(-eta/l[1]);y1=X*np.exp(-kap*eta/l[1]);z1=X*np.exp(-kap*eta/l[0])
    J=sol.jac(np.zeros(15))
    al,par,V,D,r=solve(sol,x1,x2,y1,z1,J=J,verbose=False,itmax=25)
    J=sol.jac(al)
    return S,sol,(x1,x2,y1,z1),al,J,r
G={}
def init(eta,l): G['s']=setup(eta,l)
def info(e):
    S,sol,x,al0,J,_=G['s']
    t=solve_e(sol,*x,e,al0,J)
    if t is None: return None
    al1,par,V,D,r=t
    a=route(S,par,V,'S1','s',('I','S1'),-1.0)   # backwards : winds along gamma if e>0
    b=route(S,par,V,'S2','u',('S2',"I'"),1.0)    # forwards : winds along gamma' if e>0
    na=sum(1 for q in a[0] if q==('S1','M')); nb=sum(1 for q in b[0] if q==("M'",'S2'))
    nc=sum(1 for q in a[0] if q==("M'",'S2')); nd=sum(1 for q in b[0] if q==('S1','M'))
    return e,na,nb,nc,nd,a,b,r
sh=lambda R: ' '.join(a[0]+a[1] for a in R)
if __name__=='__main__':
    eta=float(sys.argv[1]); l=tuple(float(t) for t in sys.argv[2:5]) if len(sys.argv)>4 else (2,1,2.2)
    es=[sg*10**(-2.4-0.1*k) for sg in (1,-1) for k in range(0,122)]
    with Pool(48,initializer=init,initargs=(eta,l)) as pool:
        res=pool.map(info,es,chunksize=1)
    prev=None
    for t in res:
        if t is None: continue
        e,na,nb,nc,nd,a,b,r=t
        key=(np.sign(e),na,nb,min(nc,9),min(nd,9))
        if key!=prev:
            print('e=%.3e  W^s(S1) backwards: turns along gamma (S1M) %d, passages M\'S2 %d ; W^u(S2) forwards: turns along gamma\' (M\'S2) %d, passages S1M %d ; res %.1e'%(e,na,nc,nb,nd,r))
            print('    W^s(S1) bw:',sh(a[0][:20]),' final',a[2].round(3)); print('    W^u(S2) fw:',sh(b[0][:20]),' final',b[2].round(3))
        prev=key
