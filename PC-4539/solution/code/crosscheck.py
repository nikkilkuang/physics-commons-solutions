"""Three independent estimates of the ensemble weighted by e^{-sK} (scalar model, start sigma=0.2(-1)^(x+y)): brute force (histogram of K of unbiased trajectories, own numba code tps.py),
transition-path sampling (tps.py output file) and guided cloning (C code, epm.gtime; two guide strengths).
usage: crosscheck.py L T r0*t ntraj_total nproc tps.json out.json"""
import sys,os,json,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, tps, epm
from multiprocessing import Pool
L=int(sys.argv[1]); T=float(sys.argv[2]); t=float(sys.argv[3]); nt=int(float(sys.argv[4])); npr=int(sys.argv[5]); N=L*L; Q=json.load(open(sys.argv[6])); S=np.array(Q['s'])
def cjob(a):
    s,al,sd=a; W=np.tile(tps.start(L).astype(np.float32),(M,1)); nb=20; x=np.arange(nb+1)/nb; av=al*N*np.clip(np.minimum(x/.2,(1-x)/.2),0,1); o=epm.gtime(L,T,s,t,nb,W,sd,av); K=np.array(o['K']); return s,al,float(o['lnZ'][-1]-N*t) if o['rc']==0 else -1e300,float(K.mean())
M=20000; NR=8
if __name__=='__main__':
    t0=time.time(); epm.G2(L,64,'OBc'); tps.bjob((L,T,t,10,1)); nj=4*npr
    with Pool(npr) as p: h=sum(p.map(tps.bjob,[(L,T,t,nt//nj,7000+i) for i in range(nj)],chunksize=1)); t1=time.time(); C=p.map(cjob,[(s,al,9000+100*i+10*j+r) for i,s in enumerate(S[1:]) for j,al in enumerate((0.15,0.4)) for r in range(NR)],chunksize=1)
    K=np.arange(len(h)); out=[]
    for q,s in enumerate(S):
        w=h*np.exp(-s*K); Z=w.sum()/h.sum(); kb=(w*K).sum()/w.sum()/(N*t); v=(h*np.exp(-2*s*K)).sum()/h.sum(); neff=h.sum()*Z*Z/v; ek=np.sqrt((h*np.exp(-2*s*K)*(K/(N*t)-kb)**2).sum())/w.sum(); r=dict(s=float(s),brute=[float(np.log(Z)),float(1/neff**.5),float(kb),float(ek)],neff=float(neff),tps=[Q['lnZ'][q],Q['lnZerr'][q],Q['k'][q],Q['err'][q]],tps_hot=Q['k_hot'][q],tps_cold=Q['k_cold'][q])
        for al in (0.15,0.4):
            v=[c for c in C if c[0]==s and c[1]==al]
            if v: z=np.array([c[2] for c in v]); k=np.array([c[3] for c in v])/(N*t); w=np.exp(z-z.max()); lz=z.max()+np.log(w.mean()); kk=(w*k).sum()/w.sum(); r['clone%.2f'%al]=[float(lz),float(w.std(ddof=1)/w.mean()/len(w)**.5),float(kk),float(np.sqrt((w**2*(k-kk)**2).sum())/w.sum())]
        out.append(r); print('s=%.3f  brute lnZ=%.3f(%.3f) k=%.3f(%.3f) neff=%.0f | TPS %.3f(%.3f) %.3f(%.3f) | '%(s,*r['brute'],neff,*r['tps'])+' | '.join('clone a=%.2f %.3f(%.3f) %.3f(%.3f)'%(al,*r['clone%.2f'%al]) for al in (0.15,0.4) if 'clone%.2f'%al in r))
    json.dump(dict(L=L,T=T,t=t,ntraj=int(h.sum()),M=M,nrun=NR,rows=out,Khist=[int(x) for x in np.trim_zeros(h,'b')]),open(sys.argv[7],'w')); print('brute %.0fs total %.0fs'%(t1-t0,time.time()-t0))
