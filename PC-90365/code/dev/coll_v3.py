import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data, synth, cmp2
from cats import NAMES
torch.set_num_threads(2)
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('h.npy');M=np.load('cats.npy')[:,NAMES.index('COLL')];X=torch.from_numpy(np.array(x[np.where((h<30)&M)[0]]))
c=data.clean(X);pt,eta,phi=c[:,3::3],c[:,4::3],c[:,5::3];on=pt>0;d=torch.sqrt(synth.dr2(eta[:,:8],phi[:,:8],eta[:,8:],phi[:,8:]));d=torch.where(on[:,:8,None]&on[:,None,8:],d,99.);r=pt[:,None,8:]/pt[:,:8,None].clamp(min=1)
top=((d<0.03)&(r>1.2)).any(2).any(1);near=(d<0.4).any(2).any(1);ll=torch.sqrt(synth.dr2(eta[:,:8],phi[:,:8],eta[:,:8],phi[:,:8]))+100*torch.eye(8);ll=torch.where(on[:,:8,None]&on[:,None,:8],ll,99.).flatten(1).min(1).values
soft=torch.where(on[:,:8],pt[:,:8],999.).min(1).values
nb=2017541-len(X)
for nm in ('COLL','LOCO4-COLL','LOCO5-COLL'):
    Z=np.load(f'/workspace/runs/loco/{nm}.npz');t=np.sort(cmp2.lse(Z['lb'].astype(np.float64),np.zeros(8),.5))[::-1][int(1e-5*nb)];s=cmp2.lse(Z['lc'].astype(np.float64),np.zeros(8),.5);p=torch.from_numpy(s>t)
    f=lambda m,q:f'{100*float(m[q].float().mean()):.1f} %'
    print(f'{nm}: threshold {t:.2f}, pass {100*float(p.float().mean()):.3f} % | jet on top of a lepton (dR<0.03, pT ratio>1.2): all {f(top,slice(None))}, passing {f(top,p)} | efficiency with such a jet {f(p,top)}, without {f(p,~top)} | any jet within 0.4: passing {f(near,p)} all {f(near,slice(None))}'
          +' | efficiency by pair dR '+' '.join(f'{a}-{b}: {f(p,(ll>=a)&(ll<b))}' for a,b in ((0,.02),(.02,.05),(.05,.1),(.1,.2)))+' | by jet: no jet in cone '+f(p,~near),flush=True)
