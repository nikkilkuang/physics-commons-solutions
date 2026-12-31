"""Background only: what limits the activity around a reconstructed lepton? Leptons of Z pairs, not last in slot order (all jets stored). e = pT(jet)-pT(lep); distance of the
additional activity from the lepton: d = offset * (p+e)/e (pT-weighted axis)."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data
torch.set_num_threads(4)
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('h.npy')
fit=np.where(h>=35)[0];raw=torch.from_numpy(np.array(x[fit]));lp=raw[:,3:27:3];raw=raw[(lp>0).sum(1)==2]
pt,eta,phi=raw[:,3::3],raw[:,4::3],raw[:,5::3];on=pt[:,:8]>0;r=torch.arange(len(raw));a=torch.where(on,torch.arange(8),99).min(1).values;b=torch.where(on,torch.arange(8),-1).max(1).values
sf=(a<4)==(b<4);pa,pb=pt[r,a],pt[r,b];de=eta[r,a]-eta[r,b];df=data.wrap(phi[r,a]-phi[r,b]);m=torch.sqrt(2*pa*pb*(torch.cosh(de)-torch.cos(df)));dr=torch.sqrt(de*de+df*df)
Z=sf&(m>86)&(m<96)&(dr>.8)
e0,f0=eta[r,a],phi[r,a];de,df=eta[:,8:]-e0[:,None],data.wrap(phi[:,8:]-f0[:,None]);d=torch.where(pt[:,8:]>0,torch.sqrt(de*de+df*df),9.);v,j=d.min(1);E=pt[r,8+j]-pa
n2=((d<.4).sum(1));print('Z leptons',int(Z.sum()),'jets within 0.4: 0/1/2',[int((n2[Z]==k).sum()) for k in range(3)],'min e',float(E[Z].min()))
mu=a>=4
for k,nm in ((0,'e'),(1,'mu')):
    for lo,hi in ((20,30),(30,45),(45,60),(60,100),(100,400)):
        q=Z&(mu==bool(k))&(pa>=lo)&(pa<hi)&(v<.4);p,ee,o=pa[q],E[q],v[q];D=o*(p+ee)/ee.clamp(min=1e-3);R=ee/p;g=ee>2
        H=np.histogram2d(R[g].numpy(),D[g].numpy(),bins=[[0,.05,.1,.15,.2,.25,.3,.35,.4,.45,.5,.6,.8,1.2,2,10],[0,.1,.2,.25,.3,.35,.4,.5,1]])[0].astype(int)
        print(nm,lo,hi,'n',int(q.sum()),' rows e/p, cols d 0-.1-.2-.25-.3-.35-.4-.5-1')
        for lab,row in zip(('<.05','<.1','<.15','<.2','<.25','<.3','<.35','<.4','<.45','<.5','<.6','<.8','<1.2','<2','<10'),H): print('  %5s'%lab,' '.join('%5d'%c for c in row))
