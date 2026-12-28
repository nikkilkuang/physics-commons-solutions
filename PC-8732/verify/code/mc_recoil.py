#!/usr/bin/env python3
"""Independent Monte Carlo of the recoil: discrete quanta, no diffusion approximation, no use of recoil.py formulas.
Each quantum: exponential waiting time with rate n/M, frequency from the photon+graviton number spectrum,
isotropic direction; hole momentum and mass updated one by one.  Units G=hbar=c=1.
Anchored surface: is |x|<R at mass fraction mu?   Passive shell of mass m_s=ratio*M0 (absorbs the radiation, recoils
oppositely): has |x_hole-x_shell| ever exceeded R?
usage: mc_recoil.py M0 samples_per_worker workers seed [rest|lab]
'lab' = emission isotropic in the lab frame: physically WRONG, kept only to document a failed first check.
"""
import sys, os, json, numpy as np
from concurrent.futures import ProcessPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__)); DATA=os.path.join(HERE,"..","data")
MU=[0.773004,0.5,0.2]; RATIOS=[np.inf,1.0,0.1]
RGRID=np.array([50,100,200,400,800,1200,2000,3000,4500,6000.])       # units M0^2
def spectrum():
    ws=[];ps=[]
    for s in(1,2):
        d=np.load(os.path.join(DATA,f"greybody_s{s}.npz")); w,wt=d["w"],d["wt"]
        N=(d["G"]*(2*d["ls"]+1)[:,None]).sum(0)/np.expm1(4*np.pi*w); ws.append(w); ps.append(2/(2*np.pi)*N)
    wf=np.linspace(0,2.6,40001); dens=sum(np.interp(wf,w,p,left=0) for w,p in zip(ws,ps))
    c=np.concatenate([[0],np.cumsum(0.5*(dens[1:]+dens[:-1])*np.diff(wf))]); return wf,c/c[-1],c[-1]/2   # rate*M
def run(a):
    M0,n,seed,frame=a; rng=np.random.default_rng(seed); wf,cdf,rate=spectrum()
    M=np.full(n,float(M0)); P=np.zeros((n,3)); x=np.zeros((n,3)); xs=np.zeros((len(RATIOS)-1,n,3)); mx=np.zeros((len(RATIOS),n))
    out={m:None for m in MU}; done={m:np.zeros(n,bool) for m in MU}
    rec={m:dict(x=np.zeros((n,3)),mx=np.zeros((len(RATIOS),n)),t=np.zeros(n)) for m in MU}; t=np.zeros(n); alive=np.ones(n,bool)
    while alive.any():
        i=np.nonzero(alive)[0]; dt=rng.exponential(M[i]/rate); t[i]+=dt
        x[i]+=P[i]/M[i,None]*dt[:,None]
        mx[0,i]=np.maximum(mx[0,i],np.sqrt((x[i]**2).sum(1)))
        for k,q in enumerate(RATIOS[1:]):            # shell has absorbed the radiated momentum -P and energy M0-M
            xs[k,i]-=P[i]/(q*M0+M0-M[i])[:,None]*dt[:,None]
            mx[k+1,i]=np.maximum(mx[k+1,i],np.sqrt(((x[i]-xs[k,i])**2).sum(1)))
        w=np.interp(rng.random(len(i)),cdf,wf)/(2*M[i]); u=rng.normal(size=(len(i),3)); u/=np.sqrt((u**2).sum(1))[:,None]
        # isotropic in the hole's rest frame: in the lab the quantum also carries w*v (first order in v)
        P[i]-=w[:,None]*(u if frame=='lab' else u+P[i]/M[i,None]); M[i]-=w
        for m in MU:
            j=i[(M[i]<=m*M0)&~done[m][i]]
            if len(j): done[m][j]=True; rec[m]["x"][j]=x[j]; rec[m]["mx"][:,j]=mx[:,j]; rec[m]["t"][j]=t[j]
        alive[i]=M[i]>MU[-1]*M0
    return rec
if __name__=="__main__":
    M0=float(sys.argv[1]); n=int(sys.argv[2]); wk=int(sys.argv[3]); seed=int(sys.argv[4]); frame=sys.argv[5] if len(sys.argv)>5 else 'rest'
    with ProcessPoolExecutor(wk) as ex: rs=list(ex.map(run,[(M0,n,seed*1000+k,frame) for k in range(wk)]))
    out={"M0":M0,"samples":n*wk,"R_over_M02":RGRID.tolist(),"mu":{}}
    for m in MU:
        x=np.concatenate([r[m]["x"] for r in rs])/M0**2; mx=np.concatenate([r[m]["mx"] for r in rs],1)/M0**2; t=np.concatenate([r[m]["t"] for r in rs])/M0**3
        v=(x**2).mean(); ev=(x**2).std()/np.sqrt(x.size); d=np.sqrt((x**2).sum(1))
        out["mu"][str(m)]=dict(sigma=np.sqrt(v),err=ev/(2*np.sqrt(v)),t=t.mean(),t_sd=t.std(),kurt=float((x**4).mean()/v**2),
            p_in=[float((d<R).mean()) for R in RGRID],
            never_hit={str(q):[float((mx[k]<R).mean()) for R in RGRID] for k,q in enumerate(RATIOS)})
    f=os.path.join(DATA,f"mc_recoil_M{M0:g}{'_lab' if frame=='lab' else ''}.json"); json.dump(out,open(f,"w"),indent=1)
    for m,r in out["mu"].items(): print(f"M0={M0:g} mu={m}: sigma_x/M0^2={r['sigma']:.2f}+-{r['err']:.2f}  t/M0^3={r['t']:.1f} kurtosis={r['kurt']:.3f}")
