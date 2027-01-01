"""Law of the number of events K at finite (N,t) near the equal-weight bias (solution.md, 5.3).
Every run is guided cloning in real time (guide2.c:gtime3) with an unbiased estimate of Omega(K) e^{-sK} for every K (Omega = law of K of the unbiased dynamics); the guide only decides which part of the law is sampled well.
Guide (X+x0)^{-alpha N}, x0 = alpha N T/(time left):  alpha = aa during the whole run (x=1: histories that stay active), af during the whole run (x=0: histories that freeze at once), aa up to the time x*t and af afterwards (0<x<1: histories that freeze at x*t).
Walkers are compared (and resampled if the effective number is below 0.6 M) at the block boundaries of grid(): about 5 events per walker between two of them, i.e. fine blocks while the system is active or cools, long ones while it is frozen.
(A first version used uniform blocks of length t/400; then most of the cooling happens inside the first blocks without selection, and the weight of the frozen histories comes out too small by up to a factor e^{N} at long times.)
Start: M different configurations of the unbiased steady state.
usage: finite_law.py out.json points.json nproc [seed]
point = dict(L,T,t,s,k0,ka,aa=[..],af=[..],xs=[..],xa,xf,Ma,Mf,Mx,na,nf,nx[,kmax][,model='tensor'][,G3=[[a1,a2,c],[f1,f2]]: complete guide of the tensorial model; then aa=[a1+a2], af=[f1+f2], used for the block lengths only])   (t in units 1/r0; k0, ka = events per site and time 1/r0 without bias and on the active branch, only used for the block lengths; xa, xf = exponents before and after the change for 0<x<1; na, nf, nx = runs per guide)"""
import sys,json,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, epm, guide2 as g2, tens
from multiprocessing import Pool
V='OBc'; KT=('cs1','comp5'); NBIN=600
def steady(L,T,M,rng,sp=3.0,tensor=False):
    N=L*L
    if tensor:
        w=tens.init(L,rng); tm=tens.ev(L,T,w,int(rng.integers(1<<62)),60*N,KT)/60; W=np.zeros((M,)+w.shape,np.float32)
        for m in range(M): tens.counts(L,T,w,int(rng.integers(1<<62)),sp*tm,1,KT); W[m]=w
        return W
    s=epm.init_sigma(L,rng); tm=epm.run_ev(L,T,s,int(rng.integers(1<<62)),60*N,V)/60; W=np.zeros((M,N),np.float32)
    for m in range(M): epm.run_K(L,T,s,int(rng.integers(1<<62)),sp*tm,1,V); W[m]=s
    return W
def grid(tp,x,k0,ka,af,eta):
    """block boundaries.  Events per site and time: k0 at the start, ka while active, ~ af/(time since the freeze) while cooling, <= af/(time left)+ka at the end; block = eta/(this rate)"""
    q=0.0; g=[0.0]; tf=0.0 if x<=0 else x*tp
    while q<tp*(1-1e-12):
        d=(1/k0+q/3 if q<3/ka else 1/ka) if q<tf*(1-1e-12) or x>=1 else (1/k0 if x<=0 else 1/ka)+(q-tf)/af
        d=eta*min(d,1/ka+(tp-q)/af)
        if q<tf*(1-1e-12) and x<1: d=min(d,tf-q)
        q=min(tp,q+d); g.append(q)
    g[-1]=tp; return np.array(g)
def schedule(g,tp,N,T,aa,af,x,k0,ka):
    w=np.clip((g-x*tp)*ka,0,1) if 0<x<1 else np.full(len(g),1.0 if x<=0 else 0.0); al=aa+(af-aa)*w; a=al*N*np.clip(g*k0,0,1); x0=al*N*T/np.maximum(tp-g,1e-9*tp); a[-1]=0; x0[-1]=x0[-2]; return a,x0
def schedule3(g,tp,N,T,G,x,k0,ka):
    """complete guide of the tensorial model, G = [[a1,a2,c],[f1,f2]]: exponents per site of X and Phi^(1/2) and factor c of the one-body part while active; f1, f2 after the change.  Same schedule and the same cutoff x0 as above, with the total exponent; cutoff of Phi: 2.5 x0^2/N"""
    (a1,a2,c),(f1,f2)=G; w=np.clip((g-x*tp)*ka,0,1) if 0<x<1 else np.full(len(g),1.0 if x<=0 else 0.0); up=np.clip(g*k0,0,1); left=np.maximum(tp-g,1e-9*tp); e1,e2=a1+(f1-a1)*w,a2+(f2-a2)*w; x0=(e1+e2)*up*N*T/left; a,af,cq=e1*N*up,e2*N/2*up,c*(1-w)*up*left/(left+1/ka)
    a[-1]=af[-1]=cq[-1]=0; x0[-1]=x0[-2]; return a,x0,af,2.5*x0**2/N,cq
def job(j):
    L,T,tp,M=j['L'],j['T'],j['t'],j['M']; N=L*L; rng=np.random.default_rng(j['seed']); t0=time.time(); tn=j.get('model')=='tensor'; W=steady(L,T,M,rng,tensor=tn); g=grid(tp,j['x'],j['k0'],j['ka'],j['af'],j.get('eta',5/N)); nb=len(g)-1; a,x0=schedule(g,tp,N,T,j['aa'],j['af'],j['x'],j['k0'],j['ka'])
    sd=int(rng.integers(1<<62)); o=tens.gtime3(L,T,j['s'],W,sd,g,*schedule3(g,tp,N,T,j['G3'],j['x'],j['k0'],j['ka']),KT,nc=abs(j.get('nc',-6))) if j.get('G3') else tens.gtime2(L,T,j['s'],tp,nb,W,sd,a,x0,KT,tg=g,nc=j.get('nc',12)) if tn else g2.gtime2(L,T,j['s'],tp,nb,W,sd,a,x0,0.0,nc=j.get('nc',12),tg=g)
    if o['rc']!=0: return dict(j,lnZ=-1e300,k=0,sd=0,ess=0,h=[],c=[],sec=time.time()-t0)
    w=np.exp(o['lw']-o['lw'].max()); w/=w.sum(); K=o['K'].astype(float); b=max(1,int(np.ceil(j['kmax']*N*tp/NBIN))); i=(o['K']//b).astype(int); u=np.unique(i); c=np.array([w[i==q].sum() for q in u]); km=np.array([(w*K)[i==q].sum() for q in u])/np.maximum(c,1e-300)
    k=(w*K).sum(); return dict(j,lnZ=o['lnZ'],k=k/(N*tp),sd=float(np.sqrt((w*(K-k)**2).sum())/(N*tp)),ess=float(1/(w**2).sum()),h=km.tolist(),c=c.tolist(),sec=time.time()-t0)
def lme(x): x=np.array(x,float); m=x.max(); return m+np.log(np.exp(x-m).mean())
def branch(R):
    """best guide of a family of runs: (ln mean Z, Z-weighted k)"""
    G={}
    for r in R: G.setdefault((r['aa'],r['af'],r['x']),[]).append(r)
    b=max(G.values(),key=lambda q:lme([r['lnZ'] for r in q])); z=np.array([r['lnZ'] for r in b]); w=np.exp(z-z.max()); return lme(z),(w*[r['k'] for r in b]).sum()/w.sum()
if __name__=='__main__':
    P=json.load(open(sys.argv[2])); p0=int(sys.argv[4]) if len(sys.argv)>4 else 1000003; t0=time.time(); [epm.G2(L,64,V) for L in sorted({p['L'] for p in P})]; [tens.table(L,*KT) for L in sorted({p['L'] for p in P if p.get('model')=='tensor'})]
    def jobs(i,p):
        d=dict(L=p['L'],T=p['T'],t=p['t'],s=p['s'],k0=p['k0'],ka=p['ka'],kmax=p.setdefault('kmax',3.0*p['ka']),point=i,model=p.get('model','scalar'),nc=p.get('nc',12),**(dict(G3=p['G3']) if p.get('G3') else {}))
        return [dict(d,aa=a,af=p['af'][0],x=1.0,M=p['Ma']) for a in p['aa'] for _ in range(p['na'])]+[dict(d,aa=p['aa'][0],af=a,x=0.0,M=p['Mf']) for a in p['af'] for _ in range(p['nf'])]+[dict(d,aa=p.get('xa',p['aa'][0]),af=p.get('xf',p['af'][0]),x=x,M=p['Mx']) for x in p['xs'] for _ in range(p['nx'])]
    J=[j for i,p in enumerate(P) for j in jobs(i,p)]; [j.update(seed=p0+7919*n) for n,j in enumerate(J)]; J.sort(key=lambda j:-j['L']**2*(j['L']**2+60)*j['M']*(j['t']*j['ka']*j['x']+10)); R=[[] for _ in P]      # longest runs first
    save=lambda: json.dump([dict(p,runs1=R[i]) for i,p in enumerate(P)],open(sys.argv[1],'w'))
    with Pool(int(sys.argv[3])) as pool:
        for n,r in enumerate(pool.imap_unordered(job,J,chunksize=1)):
            R[r['point']].append(r)
            if n%50==49: print('  %d/%d runs, %.0fs'%(n+1,len(J),time.time()-t0),flush=True); save()
    save()
    for i,p in enumerate(P):
        if not (any(r['x']>=1 for r in R[i]) and any(r['x']<=0 for r in R[i])): continue
        N=p['L']**2; A,F=branch([r for r in R[i] if r['x']>=1]),branch([r for r in R[i] if r['x']<=0])
        print('%s T=%.2f L=%2d r0t=%6.1f s=%.4f: act %.1f (k=%.3f) frozen %.1f (k=%.3f) -> s_eq~%.4f | '%(p.get('model','scalar'),p['T'],p['L'],p['t'],p['s'],A[0],A[1],F[0],F[1],p['s']+(A[0]-F[0])/(N*p['t']*max(A[1]-F[1],.15*A[1])))+' '.join('%.2f/%.2f/x%.2f:%.1f(%.3f)'%(r['aa'],r['af'],r['x'],r['lnZ'],r['k']) for r in sorted(R[i],key=lambda r:(-r['x'],r['aa'],r['af']))),flush=True)
    print('done %.0fs'%(time.time()-t0))
