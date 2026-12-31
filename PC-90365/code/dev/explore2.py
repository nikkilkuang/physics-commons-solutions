import numpy as np
np.set_printoptions(linewidth=200,precision=4,suppress=True)
x=np.load('/data/public/train_background.npy',mmap_mode='r')
x=np.array(x)
pt=x[:,0::3];eta=x[:,1::3];phi=x[:,2::3]
N=len(x)
lep=slice(1,9);jet=slice(9,19)
lpt=pt[:,1:9];leta=eta[:,1:9];lphi=phi[:,1:9]
jpt=pt[:,9:];jeta=eta[:,9:];jphi=phi[:,9:]
ne=(pt[:,1:5]>0).sum(1);nm=(pt[:,5:9]>0).sum(1);nj=(jpt>0).sum(1)
# duplicates: jet with same eta,phi as lepton
dup=np.zeros((N,8,10),bool); dupall=np.zeros((N,8,10),bool)
drlj=np.full((N,8,10),99.,np.float32)
B=500000
for i in range(0,N,B):
    s=slice(i,i+B)
    de=leta[s][:,:,None]-jeta[s][:,None,:]
    dp=lphi[s][:,:,None]-jphi[s][:,None,:]
    dp=np.abs(dp);dp=np.minimum(dp,2*np.pi-dp)
    ok=(lpt[s][:,:,None]>0)&(jpt[s][:,None,:]>0)
    dr=np.sqrt(de**2+dp**2);dr[~ok]=99
    drlj[s]=dr
    dup[s]=ok&(de==0)&(dp==0)
    dupall[s]=dup[s]&(lpt[s][:,:,None]==jpt[s][:,None,:])
print('fraction events with a dup jet (eta,phi same)',dup.any((1,2)).mean(),' also same pt',dupall.any((1,2)).mean())
isl=lpt>0
print('leptons total',isl.sum())
for nm_,a,b in (('e',0,4),('mu',4,8)):
    l=isl[:,a:b]
    m=drlj[:,a:b].min(2)
    v=m[l]
    print(nm_,'n',l.sum(),'dup frac',dup[:,a:b].any(2)[l].mean(),'hist mindR(l,j) edges',end=' ')
    ed=[0,1e-9,1e-4,1e-3,0.01,0.02,0.05,0.1,0.2,0.3,0.4,0.5,0.6,0.8,1,1.5,2,3,5,98,100]
    h=np.histogram(v,ed)[0]/len(v)
    for e0,e1,hh in zip(ed[:-1],ed[1:],h): print(f'[{e0:g},{e1:g}):{hh:.4f}',end=' ')
    print()
    # for dups: pT dist
    d=dup[:,a:b].any(2)&l
    print('  pT of dup leptons percentiles',np.percentile(lpt[:,a:b][d],[1,5,25,50,75,95]))
    for lo,hi in ((4,10),(10,15),(15,20),(20,23),(23,30),(30,50),(50,100),(100,10000)):
        k=l&(lpt[:,a:b]>=lo)&(lpt[:,a:b]<hi)
        mm=m[k]
        print(f'  pT {lo}-{hi}: n={k.sum()} dup={dup[:,a:b].any(2)[k].mean():.4f} dR<0.4(not dup)={((mm<0.4)&(mm>0)).mean():.4f} nojet<0.4={(mm>=0.4).mean():.4f}')
