"""What uses the background budget: composition of the held-out background above the 1e-5 and 1e-4 thresholds (dev ensemble)."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data, synth, cmp2
from cats import masks, NAMES
torch.set_num_threads(2)
LR,cls=cmp2.load('D1v3-w+D1v3-w-s1001+D1v3-w-s1002');s=cmp2.lse(LR['bkg'],np.zeros(8),0.5);o=np.argsort(-s)
x=np.load('ho_bkg.npy',mmap_mode='r');r=np.load('/workspace/scratch/h.npy')
def desc(ix):
    X=torch.from_numpy(np.array(x[np.sort(ix)]));c=data.clean(X);pt,eta,phi=c[:,3::3],c[:,4::3],c[:,5::3];on=pt[:,:8]>0
    d=synth.dr2(eta[:,:8],phi[:,:8],eta[:,8:],phi[:,8:]);nj=((d<0.16)&(pt[:,None,8:]>0)).any(2);l=synth.dr2(eta[:,:8],phi[:,:8],eta[:,:8],phi[:,:8])+100*torch.eye(8)[None];nl=((l<0.04)&(pt[:,None,:8]>0)).any(2)
    iso=(on&~nj&~nl).sum(1);nlep=on.sum(1);njet=(pt[:,8:]>0).sum(1);m=masks(X);met=c[:,0]
    f=lambda b:f'{100*b.float().mean():.0f}%'
    return dict(n=len(ix),iso0=f(iso==0),iso1=f(iso==1),iso2=f(iso==2),iso3=f(iso==3),iso4p=f(iso>=4),lep4p=f(nlep>=4),jets4p=f(njet>=4),jets6p=f(njet>=6),MET100=f(met>100),Z=f(m[:,0]),EMU=f(m[:,1]),COLL=f(m[:,4]),med_lead_lep='%.0f'%pt[:,:8].max(1).values.median(),med_HT='%.0f'%pt[:,8:].sum(1).median())
for k in (20,200,2000): print('top',k,desc(o[:k]))
print('all',desc(np.random.default_rng(0).choice(len(s),200000,replace=False)))
w=LR['bkg'][o[:200]]*0.5;w=np.exp(w-w.max(1,keepdims=True));w/=w.sum(1,keepdims=True);print('share of the classes in the score of the top 200:',dict(zip(cls,np.round(w.mean(0),2))))
