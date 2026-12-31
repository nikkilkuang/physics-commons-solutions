"""Background only: jet activity around real prompt leptons (leptons of Z pairs). For leptons that are not the last one all jets are stored: excess e = pT(jet) - pT(lepton) and axis offset of the nearest jet within 0.4."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data, synth
torch.set_num_threads(4)
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('h.npy');M=np.load('cats.npy')[:,0]   # Z candidates by reconstructed (isolated after cleaning) leptons
fit=np.where(h>=35)[0];raw=torch.from_numpy(np.array(x[fit]));lp=raw[:,3:27:3];raw=raw[(lp>0).sum(1)==2]
pt,eta,phi=raw[:,3::3],raw[:,4::3],raw[:,5::3];on=pt[:,:8]>0;r=torch.arange(len(raw));a=torch.where(on,torch.arange(8),99).min(1).values;b=torch.where(on,torch.arange(8),-1).max(1).values
sf=(a<4)==(b<4);pa,pb=pt[r,a],pt[r,b];de=eta[r,a]-eta[r,b];df=data.wrap(phi[r,a]-phi[r,b]);m=torch.sqrt(2*pa*pb*(torch.cosh(de)-torch.cos(df)));dr=torch.sqrt(de*de+df*df)
def near(i):                                      # nearest raw jet within 0.4
    e,f=eta[r,i],phi[r,i];de,df=eta[:,8:]-e[:,None],data.wrap(phi[:,8:]-f[:,None]);d=torch.where(pt[:,8:]>0,torch.sqrt(de*de+df*df),9.);v,j=d.min(1);return v,pt[r,8+j]-pt[r,i],de[r,j],df[r,j]
va,ea,xa,ya=near(a);vb,eb,xb,yb=near(b)
def tab(nm,sel,v,e,p,kind):
    for k,kn in ((0,'e '),(1,'mu')):
        for lo,hi in ((12,15),(15,17),(17,20),(20,25),(25,30),(30,40),(40,60),(60,100),(100,300)):
            q=sel&(kind==k)&(p>=lo)&(p<hi);n=int(q.sum())
            if n<60: continue
            j=v[q]<.4;E=e[q][j];P=p[q][j];V=v[q][j];sv=((E>0.2*P)|(V>.1)).float()
            qs=' '.join('%.1f'%z for z in torch.quantile(E,torch.tensor([.1,.5,.9,.99]))) if len(E)>20 else '-'
            print(f'{nm} {kn} pT {lo}-{hi}: n {n} jet stored {j.float().mean():.3f} | e quantiles 10/50/90/99 %: {qs} GeV | P(e>4) {float((E>4).float().sum()/n):.4f} P(e>6) {float((E>6).float().sum()/n):.4f} P(e>9) {float((E>9).float().sum()/n):.4f} | survives cleaning {float(sv.sum()/n):.4f} +- {float(sv.sum())**.5/n:.4f} | e/p 99 %, max {float(torch.quantile(E/P,.99)) if len(E)>20 else 0:.2f} {float((E/P).max()) if len(E) else 0:.2f}')
Z=sf&(m>86)&(m<96)&(dr>.4);S=sf&(((m>70)&(m<78))|((m>104)&(m<112)))&(dr>.4)
print('Z window',int(Z.sum()),'sidebands',int(S.sum()))
tab('first lepton, Z',Z,va,ea,pa,(a>=4).long())
tab('last lepton, Z (jets within 0.05 are missing)',Z,vb,eb,pb,(b>=4).long())
tab('last lepton, sidebands',S,vb,eb,pb,(b>=4).long())
