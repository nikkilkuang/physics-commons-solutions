"""Background only: candidate definition of the pool of lepton environments and its closure. Pool: hardest lepton of events with >= 2 leptons, if it is not the last lepton in slot order (all its jets
are stored); entries with e > 0.45 pT and activity closer than 0.2 (leptons in the core of a jet: non-prompt) dropped. Closure: last lepton of Z pairs (side bands subtracted) and lepton of W-like
single-lepton events (non-prompt part subtracted with the mT < 20 shape), both only for axis offsets >= 0.05 (smaller ones are not stored for the last lepton)."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data
torch.set_num_threads(8);torch.manual_seed(1)
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('h.npy');C=np.load('cats.npy')
fit=np.where(h>=35)[0];full=torch.from_numpy(np.array(x[fit]));nl=(full[:,3:27:3]>0).sum(1)
def near(raw,i):
    pt,eta,phi=raw[:,3::3],raw[:,4::3],raw[:,5::3];r=torch.arange(len(raw));e0,f0=eta[r,i],phi[r,i];de,df=eta[:,8:]-e0[:,None],data.wrap(phi[:,8:]-f0[:,None])
    d=torch.where(pt[:,8:]>0,torch.sqrt(de*de+df*df),9.);v,j=d.min(1);return v,pt[r,8+j]-pt[r,i],pt[r,i]
def pool(raw):
    pt=raw[:,3:27:3];on=pt>0;lead=pt.argmax(1);last=torch.where(on,torch.arange(8),-1).max(1).values;raw,lead=raw[lead!=last],lead[lead!=last]
    v,e,p=near(raw,lead);q=v<.4;v,e,p=v[q],e[q].clamp(min=0),p[q];d=torch.where(e>.3,v*(p+e)/e.clamp(min=.3),0.);core=(e>.45*p)&(d<.2);print('pool',len(p),'core dropped',int(core.sum()));return e[~core],d[~core],p[~core]
E,D,P=pool(full[nl>=2])
Zc=torch.from_numpy(C[fit][:,0].astype(bool));E2,D2,P2=pool(full[(nl>=2)&~Zc])
B=torch.tensor([30.,40.,60.,100.])
def draw(p,pl):
    e0,d0,p0=pl;k0=torch.bucketize(p0,B);o=torch.argsort(k0,stable=True);n=torch.bincount(k0,minlength=5);s=torch.cumsum(n,0)-n;b=torch.bucketize(p,B);e,d=torch.zeros(len(p)),torch.zeros(len(p));todo=torch.ones(len(p),dtype=torch.bool)
    for _ in range(4):
        i=o[s[b]+(torch.rand(len(p)).double()*n[b]).long()];ok=todo&((e0[i]<=.45*p)|(d0[i]>=.2));e[ok]=e0[i][ok];d[ok]=d0[i][ok];todo&=~ok
    return e,d
for nm,pl in (('all',(E,D,P)),('without the Z category',(E2,D2,P2))):
    print('pool',nm,'entries per bin',torch.bincount(torch.bucketize(pl[2],B),minlength=5).tolist())
    for p in (12.5,14,17,22,27,35,45,55,80,150):
        q=torch.full((1_000_000,),p);e,d=draw(q,pl);o=d*e/(q+e);s=((e>=.2*q)|(o>=.1))&(q+e>15);print(f'  pT {p}: survives {100*float(s.float().mean()):.2f} % (offset>=.05: {100*float((s&(o>=.05)).float().mean()):.2f} %), e/p>.45: {100*float((s&(e>.45*q)).float().mean()):.2f} %, >1: {100*float((s&(e>q)).float().mean()):.2f} %')
# closure on Z last leptons
raw=full[nl==2];pt,eta,phi=raw[:,3::3],raw[:,4::3],raw[:,5::3];on=pt[:,:8]>0;r=torch.arange(len(raw));a=torch.where(on,torch.arange(8),99).min(1).values;b=torch.where(on,torch.arange(8),-1).max(1).values
sf=(a<4)==(b<4);de=eta[r,a]-eta[r,b];df=data.wrap(phi[r,a]-phi[r,b]);m=torch.sqrt(2*pt[r,a]*pt[r,b]*(torch.cosh(de)-torch.cos(df)));dr=torch.sqrt(de*de+df*df)
W=sf&(m>86)&(m<96)&(dr>.8);S=sf&(((m>70)&(m<78))|((m>104)&(m<112)))&(dr>.8);v,e,p=near(raw,b);D0=v*(p+e)/e.clamp(min=.3)
def cats(e,p,o,d):
    s=(o<.4)&(o>=.05)&((e>=.2*p)|(o>=.1))&(p+e>15);return [s&(e<.45*p),s&(e>=.45*p)&(d>=.2),s&(e>=.45*p)&(d<.2)]
for lo,hi in ((12,15),(15,20),(20,25),(25,30),(30,40),(40,60)):
    w,z=W&(p>=lo)&(p<hi),S&(p>=lo)&(p<hi);N=int(w.sum())-.625*int(z.sum());c=cats(e,p,v,D0);ob=[(int((u&w).sum())-.625*int((u&z).sum()))/N for u in c];er=[(int((u&w).sum())+.39*int((u&z).sum()))**.5/N for u in c]
    q=p[w][torch.randint(0,int(w.sum()),(1_000_000,))];ee,dd=draw(q,(E,D,P));pr=[float(u.float().mean()) for u in cats(ee,q,dd*ee/(q+ee),dd)]
    print(f'Z last lepton {lo}-{hi}: e/p .2-.45: {100*ob[0]:.2f}+-{100*er[0]:.2f} pred {100*pr[0]:.2f} | >.45, d>.2: {100*ob[1]:.2f}+-{100*er[1]:.2f} pred {100*pr[1]:.2f} | >.45, d<.2: {100*ob[2]:.2f}+-{100*er[2]:.2f} pred {100*pr[2]:.2f}')
raw=full[nl==1];l=raw[:,3:27:3].argmax(1);v,e,p=near(raw,l);D0=v*(p+e)/e.clamp(min=.3);f=raw[torch.arange(len(raw)),5+3*l];mt=torch.sqrt(2*p*raw[:,0]*(1-torch.cos(f-raw[:,2])).clamp(min=0))
for lab,wsel in (('mT>60',mt>60),('mT 40-60',(mt>40)&(mt<60))):
  for lo,hi in ((23,30),(30,40),(40,60),(60,100),(100,300)):
    w,z=wsel&(p>=lo)&(p<hi),(mt<20)&(p>=lo)&(p<hi);c=cats(e,p,v,D0);core=(e>.8*p)&(v>=.05)&(D0<.15);k=int((core&w).sum())/max(int((core&z).sum()),1);N=int(w.sum())-k*int(z.sum())
    ob=[(int((u&w).sum())-k*int((u&z).sum()))/N for u in c];q=p[w][torch.randint(0,int(w.sum()),(1_000_000,))];ee,dd=draw(q,(E,D,P));pr=[float(u.float().mean()) for u in cats(ee,q,dd*ee/(q+ee),dd)]
    print(f'W-like {lab} pT {lo}-{hi} (n {int(w.sum())}, non-prompt scale {k:.2f}): e/p .2-.45: {100*ob[0]:.2f} pred {100*pr[0]:.2f} | >.45, d>.2: {100*ob[1]:.2f} pred {100*pr[1]:.2f} | >.45, d<.2: {100*ob[2]:.2f} pred {100*pr[2]:.2f}')
