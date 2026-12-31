"""Paired comparison of (ensembles of) runs. args: name=run1+run2+... ; composites: power mean alpha over classes, class- or group-balanced."""
import sys,json;sys.path.insert(0,'/workspace/code')
import numpy as np, suite
from synth import FAMILIES, GROUPS
T={r['id']:r for r in map(json.loads,open('/workspace/trials.jsonl')) if r.get('status') not in ('aborted','validation')}
def lse(l,lw,a):
    if a==0: return (l*np.exp(lw)).sum(1)/np.exp(lw).sum()
    z=a*l+lw;m=z.max(1,keepdims=True);return (m[:,0]+np.log(np.exp(z-m).sum(1))-np.log(np.exp(lw).sum()))/a
def weights(cls,cols,mode):
    if mode=='class': return np.zeros(len(cols))
    gr={f:g for g,fs in GROUPS.items() for f in fs};g=[gr.get(cls[c],cls[c]) if '>' not in cls[c] else 'CHAIN' for c in cols]
    return np.log(np.array([1/g.count(x) for x in g]))
def load(spec):
    if '&' in spec:                                  # several views: concatenate their classes
        P=[load(z) for z in spec.split('&')]
        return {k:np.concatenate([p[0][k] for p in P],1) for k in P[0][0]},[c for p in P for c in p[1]]
    rs=spec.split('+');out=None
    for r in rs:
        Z=np.load(f'/workspace/runs/{r}/logr.npz');d={k:Z[k].astype(np.float64) for k in ['bkg']+FAMILIES}
        out=d if out is None else {k:out[k]+d[k] for k in d}
    a=T[rs[0]]['args']['classes'];return {k:v/len(rs) for k,v in out.items()},a.split(',')
def logo(LR,cls,a,mode,fprs,boot=True):
    pb,sf={},{}
    for g,fs in GROUPS.items():
        c=[i for i,f in enumerate(cls) if not any(p in fs for p in f.split('>'))];w=weights(cls,c,mode);b=lse(LR['bkg'][:,c],w,a)
        for f in fs: pb[f]=b;sf[f]=lse(LR[f][:,c],w,a)
    suite.FPRS=fprs
    return suite.metrics({'bkg':b,**sf},boot=boot,per_family_bkg=pb)
def full(LR,cls,a,mode,fprs):
    c=list(range(len(cls)));w=weights(cls,c,mode);suite.FPRS=fprs
    return suite.metrics({k:lse(LR[k],w,a) for k in ['bkg']+FAMILIES},boot=False)
if __name__=='__main__':
    R=dict(s.split('=') for s in sys.argv[1:]);L={n:load(s) for n,s in R.items()};n0=list(R)[0]
    import os;P=((0.5e-5,1e-5,2e-5),(1e-4,));MODES=os.environ.get('MODES','class,group').split(',');AL=[float(v) for v in os.environ.get('ALPHAS','0,0.25,0.5,1,2').split(',')]
    ref={fp:logo(*L[n0],1,'class',fp) for fp in P}
    for n in R:
        for mode in MODES:
            for a in AL:
                o={fp:logo(*L[n],a,mode,fp) for fp in P};f=full(*L[n],a,mode,P[0])
                print(f'{n:8s} {mode} a={a:<4} '+' '.join(f"[{fp[0]:.0e}] LOGO {o[fp]['J']:.3f} ({o[fp]['J']-ref[fp]['J']:+.3f}±{(o[fp]['J_boot']-ref[fp]['J_boot']).std():.3f})" for fp in P)+f" all {f['J']:.3f} | logo "+' '.join(f'{k}:{v:.3g}' for k,v in o[P[0]]['tpr_1e-5_percent'].items())+' | all '+' '.join(f'{k}:{v:.3g}' for k,v in f['tpr_1e-5_percent'].items()),flush=True)
