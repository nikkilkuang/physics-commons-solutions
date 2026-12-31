"""Background only: purity of several definitions of prompt leptons whose jets are all stored (not last in slot order), core entries (e > 0.45 pT, activity within 0.2) dropped."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data
torch.set_num_threads(8)
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('h.npy')
fit=np.where(h>=35)[0];full=torch.from_numpy(np.array(x[fit]));nl=(full[:,3:27:3]>0).sum(1);raw=full[nl>=2]
pt,eta,phi=raw[:,3::3],raw[:,4::3],raw[:,5::3];on=pt[:,:8]>0;r=torch.arange(len(raw));last=torch.where(on,torch.arange(8),-1).max(1).values
a=torch.where(on,torch.arange(8),99).min(1).values;n2=(nl[nl>=2]==2)
def near(i):
    e0,f0=eta[r,i],phi[r,i];de,df=eta[:,8:]-e0[:,None],data.wrap(phi[:,8:]-f0[:,None]);d=torch.where(pt[:,8:]>0,torch.sqrt(de*de+df*df),9.);v,j=d.min(1);return v,pt[r,8+j]-pt[r,i],pt[r,i],(pt[:,8:]>0).sum(1)
v,e,p,nj=near(a);d=torch.where(e>.3,v*(p+e)/e.clamp(min=.3),0.);core=(e>.45*p)&(d<.2)
mt=torch.sqrt(2*p*raw[:,0]*(1-torch.cos(phi[r,a]-raw[:,2])).clamp(min=0))
sf=(a<4)==(last<4);de=eta[r,a]-eta[r,last];df=data.wrap(phi[r,a]-phi[r,last]);m=torch.sqrt(2*p*pt[r,last]*(torch.cosh(de)-torch.cos(df)));dr=torch.sqrt(de*de+df*df)
D={'Z window 86-96':n2&sf&(m>86)&(m<96)&(dr>.8),'mT>60':n2&(mt>60)&(dr>.8),'mT>60, not Z window(76-106)':n2&(mt>60)&(dr>.8)&~(sf&(m>76)&(m<106)),'mT>80':n2&(mt>80)&(dr>.8),'e mu, mT>60':n2&~sf&(mt>60)&(dr>.8),'side bands 70-81,101-112':n2&sf&(((m>70)&(m<81))|((m>101)&(m<112)))&(dr>.8)}
print('first leptons',int((v<.4).sum()),'of',len(v))
for nm,s in D.items():
    s=s&(v<.4);print(nm,int(s.sum()),'mean jets %.2f'%float(nj[s].float().mean()))
    for lo,hi in ((12,20),(20,30),(30,40),(40,60),(60,100),(100,400)):
        q=s&(p>=lo)&(p<hi);n=int(q.sum())
        if n<100: continue
        k=q&~core;o=v;sv=k&((e>=.2*p)|(o>=.1));N=int(k.sum());print(f'   pT {lo}-{hi} n {n} core {100*int((q&core).sum())/n:.2f} % | e/p .2-.45 {100*int((sv&(e<.45*p)).sum())/N:.2f} >.45 {100*int((sv&(e>=.45*p)).sum())/N:.2f} | of these offset<.05: {100*int((sv&(o<.05)).sum())/max(int(sv.sum()),1):.0f} % | quantiles of e 90,99 %: '+' '.join('%.1f'%z for z in torch.quantile(e[k],torch.tensor([.9,.99]))))
