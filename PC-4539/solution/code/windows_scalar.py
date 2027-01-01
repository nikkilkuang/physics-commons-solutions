"""Scalar model: growth rate ln rho~ of the event chain at psi=-r0 (e=0) restricted to windows of the mean cost u=X/N (hard walls +-12%).
Locates the active maximum and the localised limit u->0 (near zero stress the operator is scale invariant, so the limit does not depend on T; it is also run directly, 'mode 2', row u=0).
For every window several guide exponents are tried; the largest mean ln rho~ is kept (the finite-population bias is downward).
usage: windows_scalar.py out.json nproc nseed scale [umax=0.05] [droplet] L:T [L:T ...]     (T = number or inf; scale multiplies the population; umax: only windows with u<=umax;
 droplet: start from an active disc in a quiet background instead of a homogeneous state)"""
import sys,os,json,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, epm, scan_guided
from multiprocessing import Pool
SZ={8:(400,60),12:(300,40),16:(200,30),20:(150,24),24:(100,20)}
def grid(T):
    if T is None: return [.7,.55,.45,.36,.3,.25,.2,.15,.1,.06,.03,.01],(.4,.55,.7)
    if T>=.8: return [.9,.75,.6,.5,.4,.32,.25,.18,.12,.06,.03,.01],(.2,.35,.55)
    if T>=.4: return [1.2,1.0,.8,.65,.5,.38,.28,.18,.1,.05,.02,.007],(.1,.25,.5)
    return [2.0,1.6,1.3,1.0,.75,.5,.3,.18,.1,.05,.02,.007],(.05,.2,.5)
DROP='droplet' in sys.argv
def job(a):
    L,T,xc,M,nu,al,seed=a; N=L*L; mode=2 if xc==0 else 0 if T is None else 1; TT=1.0 if T is None else T; rng=np.random.default_rng(seed); x0=xc or 1.0
    W=scan_guided.start(L,0 if mode==2 else mode,TT,.3 if mode==2 else x0,M,rng,'OBc'); nb=40
    if DROP and mode!=2:                                                               # active disc (area fraction xc/u*, u* = position of the maximum) in a quiet background
        d=np.minimum(np.arange(L),L-np.arange(L)); r2=(d[:,None]**2+d[None,:]**2+1e-3*np.arange(N).reshape(L,L)/N).reshape(-1); us=.25 if T is None else .4 if T>=.8 else .8 if T>=.4 else 1.7; n=max(4,int(round(N*min(1,xc/us)))); mk=np.zeros(N,bool); mk[np.argsort(r2)[:n]]=True
        for m in range(M):
            w=np.where(mk,W[m],0); w[mk]-=w[mk].mean(); lo,hi=0.0,2000.0
            for _ in range(60): c=.5*(lo+hi); lo,hi=(c,hi) if scan_guided.xmean(c*w,mode,TT)<xc else (lo,c)
            W[m]=c*w
    if mode==2: W=(W/(1.5*np.abs(W).mean(1,keepdims=True))).astype(np.float32)          # localised limit: X/N=1.5<|sigma|>=1
    o=epm.gchain(L,mode,TT,0.0,W,int(nu*N),nb,int(rng.integers(1<<62)),al*N,lo=.88*x0,hi=1.12*x0,variant='OBc'); lr=o['lnrho'][nb//3:]; return dict(L=L,T=T,xc=xc,M=M,nu=nu,alpha=al,start='droplet' if DROP else 'homogeneous',lnrho=float(lr.mean()),err=float(lr.std()/len(lr)**.5),rc=o['rc'])
if __name__=='__main__':
    out,npr,ns,sc=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); A=[a for a in sys.argv[5:] if a!='droplet']; um=float(A.pop(0)[5:]) if A[0].startswith('umax=') else 9.; P=[(int(a.split(':')[0]),None if a.split(':')[1]=='inf' else float(a.split(':')[1])) for a in A]; t0=time.time(); J=[]
    for L in {p[0] for p in P}: epm.G2(L,64,'OBc')
    for ip,(L,T) in enumerate(P):
        xs,als=grid(T); M,nu=SZ[L]
        for i,x in enumerate(xs+[0]):
            if x>um: continue
            for ia,al in enumerate(als if x>=.05 else (.42,.5,.58)): J+=[(L,T,x,int(M*sc),nu,al,10**6*ip+1000*i+100*ia+s) for s in range(ns)]
    J.sort(key=lambda j:-j[0]**4*j[3]*j[4])
    with Pool(npr) as p: R=p.map(job,J,chunksize=1)
    json.dump(R,open(out,'w'))
    for L,T in P:
        print('scalar L=%d T=%s M=%d'%(L,T,int(SZ[L][0]*sc)))
        for x in sorted({r['xc'] for r in R if r['L']==L and r['T']==T},reverse=True):
            v={}; [v.setdefault(r['alpha'],[]).append(r) for r in R if r['L']==L and r['T']==T and r['xc']==x and r['rc']==0]
            print('  u=%.4f  '%x+'  '.join('a=%.2f: %.4f(%.0f)'%(a,np.mean([r['lnrho'] for r in w]),1e4*max(np.mean([r['err'] for r in w])/len(w)**.5,np.std([r['lnrho'] for r in w])/max(1,len(w)-1)**.5)) for a,w in sorted(v.items())))
    print('%.0fs'%(time.time()-t0))
