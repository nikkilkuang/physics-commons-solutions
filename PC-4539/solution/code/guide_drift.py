"""Tensorial model, event chain at e=0: what does the guided dynamics do WITHOUT selection?
A good guide U makes the state of the biased ensemble stationary already for the guided dynamics; then the mean log-weight per event stays constant.  If the guided dynamics drifts away,
the selection has to hold the population in the state, which fails when the population is small.
usage: guide_drift.py OUT.json L T(or inf) M nu0 nu1 blocks seed  a1,a2,b [a1,a2,b ...]   (nu0 events per site with selection, then nu1 without, in equal blocks)
       guide_drift.py table [FILE]   prints mean log-weight per event, elastic energy Phi/N and cost X/N (means over the walkers) after each block"""
import sys,os,json,ctypes as C
os.environ.setdefault('OMP_NUM_THREADS','1')
import numpy as np, tens, scan_tensor as st
KER=('cs1','comp5')
def cost(W,T,N,S): p=1-np.clip(1-abs(W.reshape(len(W),5,S)[:,4,:N]),0,None)**1.5; return (p if T is None else T*np.expm1(p/T)).mean(1)
def run(L,T,M,nu0,nu1,nb,seed,a1,a2,b2):
    N,S=L*L,tens.SS(L); rng=np.random.default_rng(seed); mode,TT=(0,1.0) if T is None else (1,T); W=st.start(L,T,.28 if T is None else .39,M,rng,KER); tens.load_q(T,1); tens.set_b2(b2); ph=lambda: tens.phi(L,W,KER); g=lambda n,k: tens.gchain(L,mode,TT,0.0,W,n,k,int(rng.integers(1<<62)),a1*N,KER,nc=-3)
    tens.set_phi(a2*N/2,ph()); lr=g(nu0*N,nu0)['lnrho'][nu0//2:]; l=tens.imp(); l.t_setlw.argtypes=[C.c_void_p]; GL=np.zeros((1,M)); n=nu1*N//nb; o=dict(L=L,T=T,M=M,nu0=nu0,nu1=nu1,seed=seed,a1=a1,a2=a2,b2=b2,lnrho_selection=float(lr.mean()),lw=[],phi=[float(ph().mean()/N)],x=[float(cost(W,T,N,S).mean())])
    for b in range(nb): tens.set_phi(a2*N/2,ph()); l.t_setlw(GL.ctypes.data); g(n,1); l.t_setlw(None); o['lw'].append(float(GL[0].mean()/n)); o['phi'].append(float(ph().mean()/N)); o['x'].append(float(cost(W,T,N,S).mean()))
    return o
def table(f):
    for r in json.load(open(f)):
        print('T=%s L=%d M=%d guide (%.2f, %.2f, %g): ln rho with selection %.4f; then without selection, blocks of %g events per site'%('inf' if r['T'] is None else '%g'%r['T'],r['L'],r['M'],r['a1'],r['a2'],r['b2'],r['lnrho_selection'],r['nu1']/len(r['lw'])))
        for n,k in (('mean ln w per event','lw'),('Phi/N','phi'),('X/N','x')): print('  %-20s'%n,' '.join('%.3f'%v for v in r[k]))
if __name__=='__main__':
    if sys.argv[1]=='table': table(sys.argv[2] if len(sys.argv)>2 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'../data/guide_drift.json'))
    else:
        out,L,T,M,nu0,nu1,nb,seed=sys.argv[1:9]; R=[]
        for g in sys.argv[9:]: R.append(run(int(L),None if T=='inf' else float(T),int(M),int(nu0),int(nu1),int(nb),int(seed),*[float(x) for x in g.split(',')])); json.dump(R,open(out,'w'))
