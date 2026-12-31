"""Background only: are prompt leptons that lie close to an independent hard jet kept by the data set? Density of jets in dR^2 around the lepton of single-lepton events with W-like mT
(prompt), for jets much harder than the lepton (axis hardly moved by the lepton)."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data
torch.set_num_threads(8)
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('h.npy')
fit=np.where(h>=35)[0];raw=torch.from_numpy(np.array(x[fit]));lp=raw[:,3:27:3];raw=raw[(lp>0).sum(1)==1]
pt,eta,phi=raw[:,3::3],raw[:,4::3],raw[:,5::3];r=torch.arange(len(raw));a=pt[:,:8].argmax(1);p,e0,f0=pt[r,a],eta[r,a],phi[r,a]
mt=torch.sqrt(2*p*raw[:,0]*(1-torch.cos(f0-raw[:,2])).clamp(min=0));mu=a>=4
de,df=eta[:,8:]-e0[:,None],data.wrap(phi[:,8:]-f0[:,None]);d2=torch.where(pt[:,8:]>0,de*de+df*df,99.);pj=pt[:,8:]
edges=torch.tensor([0,.0025,.01,.0225,.04,.0625,.09,.1225,.16,.2025,.25,.36,.49,.64,.81,1.])
for nm,sel in (('mT>60, pT 25-60 (prompt)',(mt>60)&(p>25)&(p<60)),('mT<20, pT 23-40, (more non-prompt)',(mt<20)&(p<40))):
    for k,kn in ((0,'e'),(1,'mu')):
        s=sel&(mu==bool(k))&(e0.abs()<1.6);n=int(s.sum())
        for lo,hi in ((15,30),(30,60),(60,120),(120,1000)):
            q=(pj[s]>=lo)&(pj[s]<hi);dd=d2[s][q];H=torch.histogram(dd,edges)[0];w=edges[1:]-edges[:-1]
            print(f'{nm} {kn} n {n} jets {lo}-{hi}: jets per lepton and unit area (dR^2*pi):',' '.join(f'{float(c/(n*3.1416*u)):.4f}' for c,u in zip(H,w)))
print('dR edges',' '.join('%.2f'%float(v**.5) for v in edges))
