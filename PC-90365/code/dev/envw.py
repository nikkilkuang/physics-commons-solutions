"""Background only: jets that contain the prompt lepton of W-like single-lepton events (mT > 60 GeV; jets with axis offset < 0.05 are not stored for the last lepton). Rate in % of the leptons
in bins of e/p = pT(jet)/pT(lepton) - 1 and of the distance d of the additional activity from the lepton."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data
torch.set_num_threads(8)
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('h.npy')
fit=np.where(h>=35)[0];raw=torch.from_numpy(np.array(x[fit]));lp=raw[:,3:27:3];raw=raw[(lp>0).sum(1)==1]
pt,eta,phi=raw[:,3::3],raw[:,4::3],raw[:,5::3];r=torch.arange(len(raw));a=pt[:,:8].argmax(1);p,e0,f0=pt[r,a],eta[r,a],phi[r,a]
mt=torch.sqrt(2*p*raw[:,0]*(1-torch.cos(f0-raw[:,2])).clamp(min=0));mu=a>=4
de,df=eta[:,8:]-e0[:,None],data.wrap(phi[:,8:]-f0[:,None]);dd=torch.where(pt[:,8:]>0,torch.sqrt(de*de+df*df),9.);v,j=dd.min(1);E=pt[r,8+j]-p;near=v<.4
re=[-9,-.05,.0,.05,.1,.15,.2,.25,.3,.35,.4,.45,.5,.6,.8,1.2,2,4,100];do=[0.05,.075,.1,.125,.15,.175,.2,.225,.25,.275,.3,.35,.4]
for nm,sel in (('mT>60',mt>60),('mT<20',mt<20)):
    for k,kn in ((0,'e'),(1,'mu')):
        for lo,hi in ((25,35),(35,45),(45,60)):
            s=sel&(mu==bool(k))&(p>=lo)&(p<hi);n=int(s.sum());q=s&near
            H=np.histogram2d((E/p)[q].numpy(),v[q].numpy(),bins=[re,do])[0]
            print(nm,kn,lo,hi,'n',n,'near',int(q.sum()),' rows e/p, cols axis offset',' '.join('%.3f'%z for z in do))
            for u,w,row in zip(re[:-1],re[1:],H):
                if row.sum(): print('  %5.2f-%5.2f'%(u,w),' '.join('%5d'%c for c in row))
