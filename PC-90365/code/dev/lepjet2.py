import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data
x=torch.from_numpy(np.load('/data/public/train_background.npy',mmap_mode='r')[:].copy())
pt,eta,phi=x[:,0::3],x[:,1::3],x[:,2::3]
s=torch.where((pt[:,1:9]>0).sum(1)>=2)[0]
lp,le,lf=pt[s,1:9],eta[s,1:9],phi[s,1:9];jp,je,jf=pt[s,9:],eta[s,9:],phi[s,9:]
d=torch.sqrt((le[:,:,None]-je[:,None])**2+data.wrap(lf[:,:,None]-jf[:,None])**2);d[~((lp[:,:,None]>0)&(jp[:,None]>0))]=9
lj=(d<0.1)&(jp[:,None]<1.2*lp[:,:,None])
has=lj.any(2);other=((d<0.4)&~lj).any(2)
on=lp>0;idx=torch.arange(8)
last=torch.where(on,idx,-1).max(1).values                      # last lepton in slot order: electrons, then muons
soft=torch.where(on,lp,torch.tensor(1e9)).argmin(1)             # softest lepton
islast=torch.nn.functional.one_hot(last,8).bool();issoft=torch.nn.functional.one_hot(soft,8).bool()
iso=on&~other
for nm,q in (('last in slot order',islast),('not last',~islast),('not last & softest',~islast&issoft),('last & not softest',islast&~issoft)):
    print(nm)
    for lo,hi in ((12,15),(15,17),(17,20),(20,30),(30,50),(50,200)):
        for fl,sl in (('e',slice(0,4)),('mu',slice(4,8))):
            k=(iso&q)[:,sl]&(lp[:,sl]>=lo)&(lp[:,sl]<hi);n=int(k.sum())
            if n>20: print(f'   {fl} pT {lo}-{hi}: n={n} P(lepton-jet)={has[:,sl][k].float().mean():.4f}',end='')
        print()
# ratio and distance distribution for isolated, not-last leptons
k=iso&~islast&has;l,i=k.nonzero(as_tuple=True)
j=torch.where(lj[l,i],d[l,i],torch.tensor(9.)).argmin(1)
r=(jp[l,j]/lp[l,i]).numpy();dr=d[l,i,j].numpy()
print('n',len(r),'exact copies',(dr==0).mean(),'ratio pct 1,10,50,75,90,99',np.percentile(r,[1,10,50,75,90,99]),'dR pct 50,75,90,99',np.percentile(dr,[50,75,90,99]))
print('non-exact: ratio pct',np.percentile(r[dr>0],[1,10,50,90,99]))
