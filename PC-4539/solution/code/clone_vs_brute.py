import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, epm, time
from multiprocessing import Pool
L=8; N=64; T=0.2; V='OBc'
def brute(seed):
    rng=np.random.default_rng(seed); s=epm.init_sigma(L,rng); epm.run_ev(L,T,s,int(rng.integers(1<<62)),5000,V)
    return epm.run_K(L,T,s,int(rng.integers(1<<62)),1.0,400000,V)      # counts in unit-time windows
def clone(a):
    S,M,seed=a; rng=np.random.default_rng(seed); s0=epm.init_sigma(L,rng); W=np.zeros((M,N),np.float32)
    for m in range(M): epm.run_ev(L,T,s0,int(rng.integers(1<<62)),40,V); W[m]=s0
    o=epm.dmc(L,1/T,float(np.exp(-S)),W,1600,0.5,int(rng.integers(1<<62)),V,trace=False); q=o['lnW'][400:]/0.5/N
    return S,M,q.mean(),q.reshape(12,-1).mean(1).std()/12**.5
if __name__=='__main__':
    t0=time.time(); ss=[-0.02,-0.01,0.01,0.02,0.04]
    with Pool(16) as p:
        a=p.map_async(clone,[(S,M,i*10+j) for i,S in enumerate(ss) for j,M in enumerate((256,2048))],chunksize=1); Ks=np.array(p.map(brute,range(16),chunksize=1)); C=a.get()
    k0=Ks.mean()/N; print('k(0)=%.5f'%k0)
    for S in ss:
        out=[]
        for t in (16,32,64):          # brute force: psi_t from windows of length t; use ratio Z_{2t}/Z_t to cancel boundary terms
            f=lambda KK,t:np.mean(np.exp(-S*(KK[:,:KK.shape[1]//t*t].reshape(KK.shape[0],-1,t).sum(2)-k0*N*t)))
            g=lambda KK:(np.log(f(KK,2*t))-np.log(f(KK,t)))/(t*N)-S*k0
            e=np.std([g(Ks[np.arange(16)!=j]) for j in range(16)])*15**.5; out.append('t=%d: %.6f(%.0f)'%(t,g(Ks),e*1e6))
        print('s=%+.2f brute '%S,'  '.join(out),' | clone ','  '.join('M=%d: %.6f(%.0f)'%(c[1],c[2],c[3]*1e6) for c in C if c[0]==S))
    print('%.0fs'%(time.time()-t0))
