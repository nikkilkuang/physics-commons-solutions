import numpy as np
np.set_printoptions(linewidth=220,precision=4,suppress=True)
x=np.load('/data/public/train_background.npy',mmap_mode='r')
x=np.array(x[:3000000])
pt=x[:,0::3];eta=x[:,1::3];phi=x[:,2::3]
def dphi(a,b):
    d=np.abs(a-b);return np.minimum(d,2*np.pi-d)
lpt=pt[:,1:9];leta=eta[:,1:9];lphi=phi[:,1:9];jpt=pt[:,9:];jeta=eta[:,9:];jphi=phi[:,9:]
lead=np.argmax(lpt,1);r=np.arange(len(x))
Lp=lpt[r,lead];Le=leta[r,lead];Lf=lphi[r,lead]
dr=np.sqrt((Le[:,None]-jeta)**2+dphi(Lf[:,None],jphi)**2);dr[jpt<=0]=99
jn=np.argmin(dr,1);dm=dr[r,jn];rat=jpt[r,jn]/Lp
print('leading lepton: 2D hist rows dR bins, cols pTj/pTl')
de=[0,1e-7,0.003,0.01,0.02,0.05,0.1,0.2,0.3,0.4];re=[0,0.5,0.8,0.95,0.999,1.001,1.05,1.1,1.2,1.3,1.5,2,3,5,100]
for lo,hi in ((23,30),(30,50),(50,100)):
    s=(Lp>lo)&(Lp<hi)
    print('pT',lo,hi,'n',s.sum());print('      ',re)
    H=np.histogram2d(dm[s],rat[s],[de,re])[0].astype(int)
    for d0,d1,row in zip(de[:-1],de[1:],H): print(f'{d0:7.0e}-{d1:5.3f}',row)
# lepton-lepton close pairs by flavour
sel=np.where((lpt>0).sum(1)>=2)[0]
lp=lpt[sel];le=leta[sel];lf=lphi[sel]
ed=[0,1e-7,1e-4,1e-3,3e-3,0.01,0.03,0.1,0.2,0.4,0.7,1,2,3,6]
for nm,A,B in (('ee',range(4),range(4)),('mm',range(4,8),range(4,8)),('em',range(4),range(4,8))):
    h=np.zeros(len(ed)-1,int)
    for a in A:
        for b in B:
            if nm!='em' and b<=a: continue
            ok=(lp[:,a]>0)&(lp[:,b]>0)
            d=np.sqrt((le[ok,a]-le[ok,b])**2+dphi(lf[ok,a],lf[ok,b])**2)
            h+=np.histogram(d,ed)[0]
    print(nm,[f'{e:g}:{c}' for e,c in zip(ed,h)])
# jets-jets min distance
ok=jpt[:,1]>0
d=np.sqrt((jeta[ok,0]-jeta[ok,1])**2+dphi(jphi[ok,0],jphi[ok,1])**2)
print('jj dR hist',np.histogram(d,[0,0.1,0.2,0.3,0.4,0.5,0.6,1,2,3,4,6])[0])
print('jet eta hist',np.histogram(jeta[jpt>0],np.linspace(-4,4,17))[0]/ (jpt>0).sum())
print('MET-related: W/QCD-like')
print('MET percentiles',np.percentile(pt[:,0],[1,5,25,50,75,95,99,99.9,99.99,99.999]))
print('lead lep percentiles',np.percentile(Lp,[1,5,25,50,75,95,99,99.9,99.99,99.999]))
print('lead jet percentiles',np.percentile(jpt[:,0][jpt[:,0]>0],[1,5,25,50,75,95,99,99.9,99.99,99.999]))
