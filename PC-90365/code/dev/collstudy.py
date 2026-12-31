"""Background only: how are two close leptons stored? jets near the last lepton (removal cone), merged jets around close pairs."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data, synth
torch.set_num_threads(3)
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('h.npy');fit=h>=35
raw=torch.from_numpy(np.array(x[np.where(fit)[0][:3000000]]));pt,eta,phi=raw[:,3::3],raw[:,4::3],raw[:,5::3];on=pt[:,:8]>0
last=torch.where(on,torch.arange(8),-1).max(1).values;n=on.sum(1);r=torch.arange(len(raw))
def nearjet(sel,idx):
    e,f=eta[sel,idx[sel]],phi[sel,idx[sel]];d=torch.sqrt((eta[sel,8:]-e[:,None])**2+data.wrap(phi[sel,8:]-f[:,None])**2);return torch.where(pt[sel,8:]>0,d,9.0).min(1).values
d=nearjet(r,last);first=torch.where(on,torch.arange(8),99).min(1).values;two=n>=2
print('dR(last lepton, nearest raw jet): counts in 0.05 bins to 0.6',torch.histc(d,12,0,0.6).long().tolist());print('fine 0-0.2 in 0.01 bins',torch.histc(d,20,0,0.2).long().tolist())
d1=nearjet(torch.where(two)[0],first);print('first of >=2 leptons:',torch.histc(d1,12,0,0.6).long().tolist())
# close pairs
q=torch.where(n==2)[0];a,b=first[q],last[q];de=eta[q,a]-eta[q,b];df=data.wrap(phi[q,a]-phi[q,b]);dr=torch.sqrt(de*de+df*df);pa,pb=pt[q,a],pt[q,b];s=pa+pb
cx=(pa*eta[q,a]+pb*eta[q,b])/s;ph=data.wrap(phi[q,b]+pa/s*df)
dj=torch.sqrt((eta[q,8:]-cx[:,None])**2+data.wrap(phi[q,8:]-ph[:,None])**2);dj=torch.where(pt[q,8:]>0,dj,9.0);v,j=dj.min(1);pj=torch.gather(pt[q,8:],1,j[:,None])[:,0]
c=data.clean(raw[q]);cj=c[:,27::3]>0;dc=torch.sqrt((c[:,28::3]-cx[:,None])**2+data.wrap(c[:,29::3]-ph[:,None])**2);surv=((dc<0.4)&cj).any(1)
for lo,hi in ((0.0,0.02),(0.02,0.05),(0.05,0.1),(0.1,0.15),(0.15,0.2),(0.2,0.25),(0.25,0.3),(0.3,0.35),(0.35,0.4),(0.4,0.45),(0.45,0.5)):
    for sm,lab in (((torch.minimum(pa,pb)>15),'softer>15'),((torch.minimum(pa,pb)<=15)&(s>20),'softer<15')):
        k=(dr>=lo)&(dr<hi)&sm
        if k.sum()<20: continue
        near=v[k]<0.1;ra=(pj/s)[k][near]
        print(f'pair dR {lo}-{hi} {lab}: n {int(k.sum())} raw jet within 0.1 of the pair axis {near.float().mean():.3f}; pT_jet/sum quantiles 10/50/90 %',' '.join('%.2f'%z for z in (torch.quantile(ra,torch.tensor([.1,.5,.9])) if len(ra)>5 else [])),f'| any jet within 0.4 after cleaning {surv[k].float().mean():.3f} | same flavour {((a[k]<4)==(b[k]<4)).float().mean():.2f}')
