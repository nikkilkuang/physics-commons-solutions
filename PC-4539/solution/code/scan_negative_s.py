"""s < 0 side at low temperature (scalar model; with "tensor" as first temperature argument: tensorial model): event chain at prescribed psi > 0 (natural units, tau0 = 1), cloning without guide.
 weight per event R/(N psi + R), growth rate rho(psi) = e^s, k = 1/<N/(N psi + R)>.  Every point is run from two starts: 'q' = unbiased steady state, 'a' = all sites far beyond yield (highly active).
 A first-order transition would show up as a jump of k(psi) and as a dependence on the start.
usage: scan_negative_s.py out.json nproc L M nu [tensor] [psi=a,b,...] T [T ...]"""
import sys,os,json,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, epm
from multiprocessing import Pool
MODEL='tensor' if 'tensor' in sys.argv else 'scalar'
PSI=[0,1e-7,1e-6,1e-5,1e-4,3e-4,1e-3,3e-3,1e-2,2e-2,4e-2,7e-2,.1,.15,.2,.3,.5,.8,1.2]
KT=('cs1','comp5')
for x in sys.argv:
    if x.startswith('psi='): PSI=[float(y) for y in x[4:].split(',')]
def job_tensor(a):
    import tens
    L,T,psi,st,M,nu,seed=a; N=L*L; rng=np.random.default_rng(seed); S=tens.SS(L); W=np.zeros((M,5*S),np.float32); t0=time.time(); r0=np.exp(-1/T); sd=lambda:int(rng.integers(1<<62)); w=tens.init(L,rng,0.0)
    for x in (.3,.1,T): tens.ev(L,max(T,x),w,sd(),(300 if x==T else 20)*N,KT)
    for m in range(M):
        if m%max(1,M//100)==0: tens.ev(L,T,w,sd(),10*N,KT)
        W[m]=w.reshape(-1)
    if st=='a': W[:,:2*S]*=4; W[:,4*S:]*=4                                  # all stresses times 4: most sites beyond yield, zero total stress kept
    e=T*(1+psi/r0); nb=40; o=tens.gchain(L,1,T,e*N,W,int(nu*N),nb,sd(),0.0,KT,nc=2,pl=0.0); h=nb//2; lr=o['lnrho'][h:]; b=lr[:len(lr)//4*4].reshape(-1,4).mean(1)
    return dict(L=L,T=T,psi=psi,start=st,M=M,nu=nu,s=float(np.log(T)+lr.mean()),err=float(b.std(ddof=1)/len(b)**.5),k=float(r0/T/o['obs'][h:-2,0].mean()),k1=float(r0/T/o['obs'][h//2:h,0].mean()),R=float((o['obs'][h:-2,1].mean()/T+1)*r0),ms=float(o['obs'][h:-2,2].mean()),rc=o['rc'],sec=time.time()-t0)
def job(a):
    if MODEL=='tensor': return job_tensor(a)
    L,T,psi,st,M,nu,seed=a; N=L*L; rng=np.random.default_rng(seed); W=np.zeros((M,N),np.float32); t0=time.time(); r0=np.exp(-1/T)
    if st=='q':
        s=epm.init_sigma(L,rng); epm.run_ev(L,max(T,.1),s,int(rng.integers(1<<62)),20*N,'OBc'); epm.run_ev(L,T,s,int(rng.integers(1<<62)),300*N,'OBc')
        for m in range(M):
            if m%max(1,M//100)==0: epm.run_ev(L,T,s,int(rng.integers(1<<62)),10*N,'OBc')
            W[m]=s
    else: x=rng.choice([-1.5,1.5],(M,N)); W[:]=x-x.mean(1,keepdims=True)
    e=T*(1+psi/r0); nb=40; o=epm.gchain(L,1,T,e*N,W,int(nu*N),nb,int(rng.integers(1<<62)),0.0,nc=2,pl=0.0); h=nb//2; lr=o['lnrho'][h:]; b=lr[:len(lr)//4*4].reshape(-1,4).mean(1)
    return dict(L=L,T=T,psi=psi,start=st,M=M,nu=nu,s=float(np.log(T)+lr.mean()),err=float(b.std(ddof=1)/len(b)**.5),k=float(r0/T/o['obs'][h:-2,0].mean()),k1=float(r0/T/o['obs'][h//2:h,0].mean()),R=float((o['obs'][h:-2,1].mean()/T+1)*r0),ms=float(o['obs'][h:-2,2].mean()),rc=o['rc'],sec=time.time()-t0)
if __name__=='__main__':
    out,npr,L,M,nu=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); Ts=[float(x) for x in sys.argv[6:] if x!='tensor' and not x.startswith('psi=')]; t0=time.time()
    if MODEL=='tensor': import tens; tens.table(L,*KT)
    else: epm.G2(L,64,'OBc')
    J=[(L,T,p,st,M,nu,1000*i+10*j+(st=='a')) for i,T in enumerate(Ts) for j,p in enumerate(PSI) for st in 'qa']
    with Pool(npr) as p: R=p.map(job,J,chunksize=1)
    json.dump(R,open(out,'w'))
    for T in Ts:
        print('%s T=%g L=%d M=%d nu=%g'%(MODEL,T,L,M,nu))
        for p_ in PSI:
            v={r['start']:r for r in R if r['T']==T and r['psi']==p_}; print('  psi=%8.1e | '%p_+' | '.join('%s: s=%8.4f(%3.0f) k=%.4g (%.4g) <R>/N=%.3g <|s|>=%.3f'%(q,v[q]['s'],1e4*v[q]['err'],v[q]['k'],v[q]['k1'],v[q]['R'],v[q]['ms']) for q in 'qa'))
    print('%.0fs'%(time.time()-t0))
