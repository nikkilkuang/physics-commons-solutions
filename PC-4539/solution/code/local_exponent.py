"""Scale-invariant (localised) limit of the event chain at psi=-r0: cost X=(3/2)Sum|sigma_j|, kick density e^{-1} (the limit |sigma|->0 of the model at any T).
Homogeneity: functions X^{-a}phi(shape) are preserved, with growth factor Lambda(a).  Guided cloning with guide X^{-a}, a=alpha N, no walls, measures ln Lambda(alpha N).
After every N events each walker is rescaled to X=N (an exact symmetry), so single precision is no limitation.  By-product: the drift v=<d ln X per N events>; it vanishes at the minimum of Lambda.
 ln rho_loc = min_alpha ln Lambda.
usage: local_exponent.py out.json nproc nseed L [L ...]"""
import sys,os,json,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, epm, scan_guided
from multiprocessing import Pool
AL=(.36,.40,.44,.48,.52,.56,.60,.65,.70); SZ={8:(1600,60),12:(1200,40),16:(800,30),24:(500,20),32:(300,16)}
def job(a):
    L,al,seed=a; N=L*L; M,nu=SZ[L]; rng=np.random.default_rng(seed); W=scan_guided.start(L,0,1.0,.3,M,rng,'OBc'); lr=[]; dr=[]
    X=1.5*np.abs(W).mean(1); W/=X[:,None]
    for c in range(nu):
        o=epm.gchain(L,2,1.0,0.0,W,N,1,int(rng.integers(1<<62)),al*N,nc=16,variant='OBc')
        if o['rc']: return dict(L=L,alpha=al,rc=o['rc'])
        W/=(1.5*np.abs(W).mean(1))[:,None]; lr.append(float(o['lnrho'][0])); dr.append(float(np.mean(np.log(o['xf']))))
    h=nu//4; lr=np.array(lr[h:]); n=len(lr)//3*3; b=lr[:n].reshape(-1,3).mean(1); return dict(L=L,alpha=al,M=M,nu=nu,lnL=float(lr.mean()),err=float(b.std(ddof=1)/len(b)**.5),rc=0,v=float(np.mean(dr[h:])))
if __name__=='__main__':
    out,npr,ns=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); Ls=[int(x) for x in sys.argv[4:]]; t0=time.time(); [epm.G2(L,64,'OBc') for L in Ls]
    J=[(L,al,1000*L+10*i+r) for L in sorted(Ls,reverse=True) for i,al in enumerate(AL) for r in range(ns)]
    with Pool(npr) as p: R=p.map(job,J,chunksize=1)
    json.dump(R,open(out,'w'))
    for L in Ls:
        print('L=%d'%L); 
        for al in AL: v=[r for r in R if r['L']==L and r['alpha']==al and r['rc']==0]; print('  alpha=%.2f ln Lambda=%.4f(%.0f)  drift of ln X per N events %.3f'%(al,np.mean([r['lnL'] for r in v]),1e4*max(np.mean([r['err'] for r in v])/len(v)**.5,np.std([r['lnL'] for r in v])/max(1,len(v)-1)**.5),np.mean([r['v'] for r in v])) if v else '  alpha=%.2f failed'%al)
    print('%.0fs'%(time.time()-t0))
