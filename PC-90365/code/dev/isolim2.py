"""Background only: closure of the environment model for soft prompt leptons. Last lepton of a Z pair (jets with axis offset < 0.05 are not stored), side bands subtracted, compared with the
prediction from the pool of not-last Z leptons with 30 < pT < 60 (excess e and position d of the additional activity independent of the lepton pT)."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data
torch.set_num_threads(4);torch.manual_seed(1)
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('h.npy')
fit=np.where(h>=35)[0];raw=torch.from_numpy(np.array(x[fit]));lp=raw[:,3:27:3];raw=raw[(lp>0).sum(1)==2]
pt,eta,phi=raw[:,3::3],raw[:,4::3],raw[:,5::3];on=pt[:,:8]>0;r=torch.arange(len(raw));a=torch.where(on,torch.arange(8),99).min(1).values;b=torch.where(on,torch.arange(8),-1).max(1).values
sf=(a<4)==(b<4);pa,pb=pt[r,a],pt[r,b];de=eta[r,a]-eta[r,b];df=data.wrap(phi[r,a]-phi[r,b]);m=torch.sqrt(2*pa*pb*(torch.cosh(de)-torch.cos(df)));dr=torch.sqrt(de*de+df*df)
W=sf&(m>86)&(m<96)&(dr>.8);S=sf&(((m>70)&(m<78))|((m>104)&(m<112)))&(dr>.8)
def near(i):
    e0,f0=eta[r,i],phi[r,i];de,df=eta[:,8:]-e0[:,None],data.wrap(phi[:,8:]-f0[:,None]);d=torch.where(pt[:,8:]>0,torch.sqrt(de*de+df*df),9.);v,j=d.min(1);return v,pt[r,8+j]-pt[r,i],de[r,j],df[r,j]
va,ea,xa,ya=near(a);vb,eb,xb,yb=near(b)
def cat(e,p,o):                                              # categories of stored, surviving jets with offset >= 0.05
    D=o*(p+e)/e.clamp(min=1e-3);R=e/p;s=(o<.4)&(o>=.05)&((R>=.2)|(o>=.1))&(p+e>15)
    return [s&(R<.2),s&(R>=.2)&(R<.45)&(D<.3),s&(R>=.2)&(R<.45)&(D>=.3),s&(R>=.45)&(R<1)&(D<.3),s&(R>=.45)&(R<1)&(D>=.3),s&(R>=1)&(D<.3),s&(R>=1)&(D>=.3)]
names=['e/p<.2, off>.1','.2-.45 d<.3','.2-.45 d>.3','.45-1 d<.3','.45-1 d>.3','>1 d<.3','>1 d>.3']
q=W&(pa>=30)&(pa<60);P,Epool,X,Y=pa[q],ea[q],xa[q],ya[q];O=va[q];D=O*(P+Epool)/Epool.clamp(min=1e-3)
for lab,keep in (('all pool entries',torch.ones(len(P),dtype=torch.bool)),('without e>0.45p & d<0.2',~((Epool>.45*P)&(D<.2)))):
    e,d=Epool[keep],D[keep];print(lab,len(e))
    for lo,hi in ((12,15),(15,20),(20,25),(25,30),(30,40)):
        sW=W&(pb>=lo)&(pb<hi);sS=S&(pb>=lo)&(pb<hi);nw,ns=int(sW.sum()),int(sS.sum())
        cw=[int((c&sW).sum()) for c in cat(eb,pb,vb)];cs=[int((c&sS).sum()) for c in cat(eb,pb,vb)]
        f=10/16;N=nw-f*ns;obs=[(u-f*w)/N for u,w in zip(cw,cs)];er=[(u+f*f*w)**.5/N for u,w in zip(cw,cs)]
        p=pb[sW][torch.randint(0,nw,(2_000_000,))];i=torch.randint(0,len(e),(2_000_000,));o=d[i]*e[i]/(p+e[i]);pr=[float(c.float().mean()) for c in cat(e[i],p,o)]
        print(f'  pT {lo}-{hi} N {N:.0f} | '+' | '.join(f'{n}: {100*u:.2f}+-{100*v:.2f} pred {100*w:.2f}' for n,u,v,w in zip(names,obs,er,pr))+f' | sum {100*sum(obs):.2f}+-{100*sum(v*v for v in er)**.5:.2f} pred {100*sum(pr):.2f}')
