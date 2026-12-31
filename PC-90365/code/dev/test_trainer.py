"""Refactored Trainer = old fit (same seeds -> identical weights), incl. a second network trained with the same Trainer."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, importlib.util
torch.set_num_threads(2)
import nets, trainlib
sp=importlib.util.spec_from_file_location('tl_old','/workspace/scratch/trainlib_old.py');old=importlib.util.module_from_spec(sp);sp.loader.exec_module(old)
x=np.load('/data/public/train_background.npy',mmap_mode='r')
xf=torch.from_numpy(np.array(x[:200000]));xv=torch.from_numpy(np.array(x[200000:230000]))
C=['A1','O2','S','K','V'];kw=dict(steps=60,bs=2048,rounds=2,pool=20000,nval=3000,evals=2)
def mk(s): torch.manual_seed(s); return nets.SetNet(len(C)+1,d=16,h=24,top=(32,))
q=lambda s:None
a=[]
for s in (1000,1001):
    n=mk(s); h=old.fit(n,xf,xv,C,log=q,seed=s,**kw); a.append((n.state_dict(),h))
n0=mk(5);T=trainlib.Trainer(n0.pre,n0.keys,xf,xv,C,log=print);b=[]
for s in (1000,1001):
    n=mk(s); h=T.fit(n,seed=s,**kw); b.append((n.state_dict(),h))
for (u,hu),(v,hv) in zip(a,b):
    print('max weight diff',max(float((u[k].float()-v[k].float()).abs().max()) for k in u),'val CE',hu[-1][2],hv[-1][2])
