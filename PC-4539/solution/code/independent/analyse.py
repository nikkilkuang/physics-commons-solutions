"""Separately written program (internal AI reviewer 15b) for the tensorial model at e = 0 (solution.md 6.3, "The same program at larger sizes").
popf.c, drvg.py, jobg.py were written from scratch by reviewer 15b, who had only sections 1.1, 1.2, 2, 4.1 and 6.1 of solution.md (the array size in popf.c was enlarged for L = 24).  We ran them at L = 12, 16, 24.
Guide (X/N+.01)^(-a1 N) (Phi/N+.01)^(-a2 N/2), 8 candidates per event, resampling when the effective population falls below M/2; needs AVX-512.
build:   python3 -m ziglang cc -O3 -march=native -ffast-math -fno-finite-math-only -mprefer-vector-width=512 -shared -fPIC -o libpopf.so popf.c -lm ; mkdir -p res
run:     python3 jobg.py queue.txt      one line per run, e.g. dict(tag='Q',L=12,T=1.0,e=0,a1=.18,a2=.42,c=.01,M=32000,evs=60,seed=205,amp=.47) ; T=inf for T = infinity.  The line is removed from the file when the run starts.  Several workers can share one file.
analyse: python3 analyse.py OUT.json    res/*.npz -> one row per run: ln rho~ (mean of the last evs-25 events per site), its error from averages over 4, 8 and 12 events per site, second cumulant (bias), k from N/X of the ancestors 8-15 events per site back"""
import numpy as np, glob, json, sys
def ana(fn,burn=25.):
    z=np.load(fn); p=json.loads(str(z['par'])); lr=z['lr']; anc=z['anc']; bl=p['bl']; N=p['L']**2; B=len(lr); b0=int(round(burn/bl)); x=lr[b0:]
    def winerr(y,w):
        m=int(round(w/bl)); k=len(y)-m+1; s=np.array([y[i:i+m].mean() for i in range(k)]); v=s.var()*len(y)/(len(y)-m); return v*m/len(y)
    vm=np.mean([winerr(x,w) for w in (4,8,12)]); err=np.sqrt(vm); bias=0.5*vm*len(x)*bl*N
    d=np.array([np.mean([anc[b+int(round(l/bl)),b] for l in (8,10,12,15)]) for b in range(b0,B-int(round(15/bl)))]); kv=np.mean([winerr(d,w) for w in (4,6,8)]); k=1/d.mean(); ke=np.sqrt(kv)*k*k
    return dict(L=p['L'],T=None if p['T']=='inf' else float(p['T']),a1=p['a1'],a2=p['a2'],M=p['M'],evs=p['evs'],seed=p['seed'],amp=p['amp'],lnrho=float(x.mean()),err=float(err),bias=float(bias),kT=float(k),ekT=float(ke),sec=float(p['t']),blocks=[round(float(v),5) for v in lr])
if __name__=='__main__':
    R=sorted([ana(f) for d in (sys.argv[2:] or ['res']) for f in glob.glob(d+'/*.npz')],key=lambda r:(r['T'] or 99,r['L'],r['a1'],r['M'])); json.dump(R,open(sys.argv[1],'w'))
    for r in R: print({k:v for k,v in r.items() if k!='blocks'})
