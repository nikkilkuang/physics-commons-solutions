import numpy as np
np.set_printoptions(linewidth=200,precision=4,suppress=True)
x=np.load('/data/public/train_background.npy',mmap_mode='r')
x=np.array(x)
pt=x[:,0::3];eta=x[:,1::3];phi=x[:,2::3]
N=len(x)
lpt=pt[:,1:9];leta=eta[:,1:9];lphi=phi[:,1:9]
jpt=pt[:,9:];jeta=eta[:,9:];jphi=phi[:,9:]
isl=lpt>0
def dphi(a,b):
    d=np.abs(a-b);return np.minimum(d,2*np.pi-d)
sel=np.where(isl.sum(1)>=2)[0]
print('events >=2 leptons',len(sel))
lp=lpt[sel];le=leta[sel];lf=lphi[sel];jp=jpt[sel];je=jeta[sel];jf=jphi[sel]
drlj=np.sqrt((le[:,:,None]-je[:,None,:])**2+dphi(lf[:,:,None],jf[:,None,:])**2)
ok=(lp[:,:,None]>0)&(jp[:,None,:]>0)
dup=ok&(np.abs(lp[:,:,None]-jp[:,None,:])<1e-3*lp[:,:,None])&(drlj<0.02)
drlj_nd=np.where(ok&~dup,drlj,99.)
nearj=(drlj_nd.min(2)<0.4)
drll=np.sqrt((le[:,:,None]-le[:,None,:])**2+dphi(lf[:,:,None],lf[:,None,:])**2)
okl=(lp[:,:,None]>0)&(lp[:,None,:]>0)&~np.eye(8,dtype=bool)
drll=np.where(okl,drll,99.)
mll=drll.min(2)
iso=(lp>0)&~nearj&(mll>0.4)
niso=iso.sum(1);nisoe=iso[:,:4].sum(1);nisom=iso[:,4:].sum(1)
nl=(lp>0).sum(1)
print('rows n_l, cols n_iso (no non-dup jet<0.4, no other lepton<0.4)')
t=np.zeros((9,9),int);np.add.at(t,(nl,niso),1);print(t[:8,:6])
print('niso>=3 split e/mu');
for a in range(5):
    for b in range(5):
        if a+b>=3:
            print(a,b,((nisoe==a)&(nisom==b)).sum())
# for niso>=3 look at soft vs hard, Z mass
def mass(i,j,s):
    m2=2*lp[s,i]*lp[s,j]*(np.cosh(le[s,i]-le[s,j])-np.cos(lf[s,i]-lf[s,j]))
    return np.sqrt(np.maximum(m2,0))
s3=np.where(niso>=3)[0]
print('n niso>=3',len(s3))
# best SF mass closest to Z
best=np.full(len(s3),1e9)
for a in range(8):
    for b in range(a+1,8):
        if (a<4)==(b<4):
            m=mass(a,b,s3);good=(lp[s3,a]>0)&(lp[s3,b]>0)
            best=np.where(good&(np.abs(m-91.2)<np.abs(best-91.2)),m,best)
print('SF pair mass hist (3 iso lep)',np.histogram(best,[0,10,20,30,40,50,60,70,80,86,96,100,120,150,200,1e8,1e10]))
print('MET in niso>=3',np.percentile(pt[sel][s3,0],[5,25,50,75,95]))
print('sum lepton pT in niso>=3',np.percentile(lp[s3].sum(1),[5,25,50,75,95]))
print('njet in niso>=3',np.bincount((jp[s3]>0).sum(1)))
lsort=np.sort(np.where(iso[s3],lp[s3],0),1)[:,::-1]
print('3rd iso lep pt pct',np.percentile(lsort[:,2],[5,25,50,75,95,99]))
s4=np.where(niso>=4)[0]
print('niso>=4',len(s4))
for k in s4[:20]:
    r=x[sel[k]]
    print('MET',r[0].round(1),'e',[tuple(np.round(v,2)) for v in r[3:15].reshape(4,3) if v[0]>0],'mu',[tuple(np.round(v,2)) for v in r[15:27].reshape(4,3) if v[0]>0],'j',[tuple(np.round(v,2)) for v in r[27:].reshape(10,3) if v[0]>0])
