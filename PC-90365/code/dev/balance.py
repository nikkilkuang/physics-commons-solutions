import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data
from synth import FAMILIES
np.set_printoptions(precision=3,suppress=True,linewidth=200)
def bal(x):
    x=torch.from_numpy(np.array(x[:300000]));x=data.clean(x)
    pt,eta,phi=x[:,0::3],x[:,1::3],x[:,2::3]
    de=eta[:,1:9,None]-eta[:,None,9:];dp=data.wrap(phi[:,1:9,None]-phi[:,None,9:])
    injet=(((de*de+dp*dp)<0.16)&(pt[:,None,9:]>0)&(pt[:,None,9:]>pt[:,1:9,None])).any(2)
    w=torch.cat([torch.ones(len(x),1),(~injet).float(),torch.ones(len(x),10)],1)
    sx=(w*pt*torch.cos(phi)).sum(1);sy=(w*pt*torch.sin(phi)).sum(1)
    # jet-jet closest distance
    d=eta[:,9:,None]-eta[:,None,9:];f=data.wrap(phi[:,9:,None]-phi[:,None,9:]);on=(pt[:,9:,None]>0)&(pt[:,None,9:]>0)&~torch.eye(10,dtype=bool)
    r=torch.where(on,torch.sqrt(d*d+f*f),torch.tensor(9.)).amin((1,2))
    return torch.sqrt(sx*sx+sy*sy).numpy(),(r<0.38).float().mean().item()
b,o=bal(np.load('ho_bkg.npy',mmap_mode='r'));print('bkg   |MET+visible| percentiles 10,50,90,99,99.9',np.percentile(b,[10,50,90,99,99.9]),'jj overlap frac',o)
for f in FAMILIES:
    b,o=bal(np.load(f'suite_{f}.npy',mmap_mode='r'));print(f'{f:5s}',np.percentile(b,[10,50,90,99,99.9]),'jj overlap frac',round(o,5))
