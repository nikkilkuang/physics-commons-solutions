import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, suite, data
from synth import FAMILIES
rid,fam=sys.argv[1],sys.argv[2]
Z=np.load(f'/workspace/runs/{rid}/logr.npz');c=FAMILIES.index(fam)
b=Z['bkg'][:,c];s=Z[fam][:,c];t=np.sort(b)[::-1][20]
print('threshold log r',t,'TPR',(s>t).mean())
x=torch.from_numpy(np.load(f'suite_{fam}.npy'));xb=torch.from_numpy(np.load('ho_bkg.npy'))
def desc(x):
    x=data.clean(x);pt,eta,phi=x[:,0::3],x[:,1::3],x[:,2::3]
    lp,le,lf=pt[:,1:9],eta[:,1:9],phi[:,1:9];jp,je,jf=pt[:,9:],eta[:,9:],phi[:,9:]
    d=torch.sqrt((le[:,:,None]-je[:,None])**2+data.wrap(lf[:,:,None]-jf[:,None])**2);d[~((lp[:,:,None]>0)&(jp[:,None]>0))]=9
    dl=torch.sqrt((le[:,:,None]-le[:,None])**2+data.wrap(lf[:,:,None]-lf[:,None])**2);dl[~((lp[:,:,None]>0)&(lp[:,None]>0))]=9;dl[:,range(8),range(8)]=9
    iso=(lp>0)&(d.amin(2)>0.4)&(dl.amin(2)>0.2)
    return (iso[:,:4]).sum(1),(iso[:,4:]).sum(1),(lp>0).sum(1),(jp>0).sum(1)
a=desc(x);bb=[torch.cat(z) for z in zip(*[desc(xb[i:i+500000]) for i in range(0,len(xb),500000)])]
S=torch.from_numpy(s>t)
print('class (n_iso_e,n_iso_mu): frac of family, eff above threshold, bkg frac')
for e in range(4):
    for m in range(4):
        q=(a[0]==e)&(a[1]==m);p=(bb[0]==e)&(bb[1]==m)
        if q.sum()>200: print(e,m,'q %.4f'%q.float().mean(),'eff %.3f'%S[q].float().mean(),'contrib %.4f'%(S&q).float().mean(),'p %.2e'%p.float().mean())
def f(v): return ' '.join(f'({a:.0f},{b:.2f},{c:.2f})' for a,b,c in v if a>0)
print('examples passing')
for k in torch.where(S&(a[0]+a[1]==int(sys.argv[3])))[0][:14]:
    e=x[k].numpy();print(f'lr={s[k]:.1f} MET({e[0]:.0f},{e[2]:.2f}) e[{f(e[3:15].reshape(4,3))}] mu[{f(e[15:27].reshape(4,3))}] j[{f(e[27:].reshape(10,3))}]')
