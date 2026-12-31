"""ZALL, class 1 (exactly one lepton with a surviving jet, excess < 0.45 pT): how many of the 86-96 GeV pairs are not prompt pairs? Same definition in the side bands 70-78 and 104-112 GeV (HO)."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np,torch,data,synth
torch.set_num_threads(3);x=np.load('ho_bkg.npy',mmap_mode='r');n={}
for i in range(0,len(x),200000):
    c=data.clean(torch.from_numpy(np.array(x[i:i+200000])));pt,eta,phi=c[:,3::3],c[:,4::3],c[:,5::3];on=pt[:,:8]>0;q=on.sum(1)==2;pt,eta,phi,on=pt[q],eta[q],phi[q],on[q];r=torch.arange(len(pt));a=torch.where(on,torch.arange(8),9).min(1).values;b=torch.where(on,torch.arange(8),-1).max(1).values
    m=torch.sqrt((2*pt[r,a]*pt[r,b]*(torch.cosh(eta[r,a]-eta[r,b])-torch.cos(phi[r,a]-phi[r,b]))).clamp(min=0));sf=(a<4)==(b<4)
    d=synth.dr2(eta[:,:8],phi[:,:8],eta[:,8:],phi[:,8:]);near=(d<.16)&(pt[:,None,8:]>0)&on[:,:,None];ex=torch.where(near,pt[:,None,8:]-1.45*pt[:,:8,None],torch.tensor(-1.));nl=near.any(2);hard=(ex>0).any(2);one=(nl.sum(1)==1)&(near.sum((1,2))==1)&~hard.any(1);zero=~nl.any(1)
    for k,s in (('peak',(m>86)&(m<96)),('side',((m>70)&(m<78))|((m>104)&(m<112)))):
        for t,u in (('with',one),('without',zero)): n[k,t]=n.get((k,t),0)+int((sf&s&u).sum())
print(n,'| non-prompt or off-peak share: with jet %.0f %%, without %.0f %%'%tuple(100*n['side',t]*10/16/n['peak',t] for t in ('with','without')))
