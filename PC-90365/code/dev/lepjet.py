import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data
np.set_printoptions(linewidth=200,precision=3,suppress=True)
x=torch.from_numpy(np.load('/data/public/train_background.npy',mmap_mode='r')[:6000000].copy())
pt,eta,phi=x[:,0::3],x[:,1::3],x[:,2::3]
lp,le,lf=pt[:,1:9],eta[:,1:9],phi[:,1:9];jp,je,jf=pt[:,9:],eta[:,9:],phi[:,9:]
nl=(lp>0).sum(1)
def match(s):
    d=torch.sqrt((le[s][:,:,None]-je[s][:,None])**2+data.wrap(lf[s][:,:,None]-jf[s][:,None])**2);d[~((lp[s][:,:,None]>0)&(jp[s][:,None]>0))]=9
    m,i=d.min(2);r=torch.gather(jp[s],1,i)/lp[s].clamp(min=1)
    return m,r
def show(name,s):
    m,r=match(s);on=lp[s]>0
    print(name,'events',len(s))
    for fl,sl in (('e',slice(0,4)),('mu',slice(4,8))):
        for lo,hi in ((15,20),(20,23),(23,30),(30,40),(40,60),(60,200)):
            q=on[:,sl]&(lp[s][:,sl]>=lo)&(lp[s][:,sl]<hi);n=int(q.sum())
            if n<50: continue
            a=m[:,sl][q];b=r[:,sl][q]
            lj=((a<0.1)&(b<1.2)).float().mean();ex=((a==0)).float().mean();hf=((a<0.4)&~((a<0.1)&(b<1.2))).float().mean()
            print(f'  {fl} pT {lo}-{hi} n={n}: lepton-jet {lj:.3f} (exact copy {ex:.3f}), other jet<0.4 {hf:.3f}, none {1-lj-hf:.3f}')
one=torch.where(nl==1)[0];show('exactly one lepton',one[:1500000])
two=torch.where(nl==2)[0]
# Z window: same flavour, 80<m<100
t=two;L=lp[t];top=torch.topk(L,2,dim=1).indices
a,b=top[:,0],top[:,1];g=lambda z,i:torch.gather(z[t],1,i[:,None])[:,0]
m=torch.sqrt(2*g(lp,a)*g(lp,b)*(torch.cosh(g(le,a)-g(le,b))-torch.cos(g(lf,a)-g(lf,b))))
sf=(a<4)==(b<4)
show('Z window same flavour',t[sf&(m>80)&(m<100)])
show('two leptons, different flavour',t[~sf])
show('two leptons, same flavour, off Z',t[sf&~((m>80)&(m<100))])
show('>=3 leptons',torch.where(nl>=3)[0])
