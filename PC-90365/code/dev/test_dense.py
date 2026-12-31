"""sparse and dense evaluation of the same network must agree; rotation / reflection invariance"""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, nets, store
from synth import Synth
torch.set_num_threads(4)
x=torch.from_numpy(np.load('/workspace/scratch/ho_bkg.npy',mmap_mode='r')[:200000].copy())
S=Synth(x,3);xx=torch.cat([x[:3000],S.make('O3',3000),S.make('A3',3000),S.make('S',3000)])
for cls in (nets.SetNet,nets.MPNet):
    torch.manual_seed(1);n=cls(8);st=store.build(n.pre,xx,keys=n.keys);n.fit_norm(st)
    with torch.no_grad():
        a=n.sparse(st.batch(torch.arange(len(xx))));b=n(xx)
        i=torch.randperm(len(xx))[:4000];from store import cat_batches
        c=n.sparse(cat_batches(st.batch(i[:1000]),st.batch(i[1000:])))
        # rotation + reflection
        y=xx.clone();al=1.234
        occ=y[:,0::3]>0;ph=y[:,2::3];y[:,2::3]=torch.where(occ,nets.wrap(ph+al),ph);y[:,1::3]*=-1
        d=n(y)
    print(cls.__name__,'params',sum(p.numel() for p in n.parameters()),'max|sparse-dense|',float((a-b).abs().max()),'cat',float((c-b[i]).abs().max()),'rot+refl',float((d-b).abs().max()))
