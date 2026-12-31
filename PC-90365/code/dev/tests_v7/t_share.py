"""Share of events completed with a hidden jet, by population and lepton pT, from the actual code."""
from common7 import *
from synth import *
raw=load(H>=35); c=blocks(data.clean,raw); act=blocks(lepton_activity,raw); del raw
S=Synth.__new__(Synth); S.g=torch.Generator().manual_seed(9); S.activity=act; t=time.time(); y=S.complete(c.clone()); print('complete',round(time.time()-t,1),'s, share',len(S.completed)/len(c))
comp=torch.zeros(len(c),dtype=torch.bool); comp[S.completed]=True
def info(x):
    pt,eta,phi=x[:,3::3],x[:,4::3],x[:,5::3]; on=pt[:,:8]>0; n=torch.arange(len(x)); la=last_lepton(pt)
    d=torch.where((pt[:,None,8:]>0)&on[:,:,None],dr2(eta[:,:8],phi[:,:8],eta[:,8:],phi[:,8:]),9.).amin(2); dl=d[n,la].clone(); d[n,la]=9.
    oth=(d<.16).any(1); a=torch.where(on,torch.arange(8),9).min(1).values.clamp(max=7); d2=(eta[n,a]-eta[n,la])**2+data.wrap(phi[n,a]-phi[n,la])**2
    m=torch.sqrt((2*pt[n,a]*pt[n,la]*(torch.cosh(eta[n,a]-eta[n,la])-torch.cos(phi[n,a]-phi[n,la]))).clamp(min=0)); sf=(a<4)==(la<4)
    return on.sum(1),oth,torch.where(sf&(on.sum(1)==2)&(d2>.64),m,0.),pt[n,la],dl,torch.sqrt((2*pt[n,la]*x[:,0]*(1-torch.cos(x[:,2]-phi[n,la]))).clamp(min=0))
nl,oth,m,p,dl,mt=blocks(info,c); free=dl>.16
yj=y[S.completed]; q=torch.arange(len(yj)); la=last_lepton(yj[:,3::3]); d=(yj[:,28::3]-yj[q,4+3*la][:,None])**2+data.wrap(yj[:,29::3]-yj[q,5+3*la][:,None])**2; d=torch.where(yj[:,27::3]>0,d,9.); v,j=d.min(1); e=torch.zeros(len(c)); e[S.completed]=yj[q,27+3*j]/yj[q,3+3*la]-1; print('max offset',float(torch.sqrt(v.max())))
for nm,g in (('1 lepton, mT < 30',(nl==1)&(mt<30)),('1 lepton, mT 30-60',(nl==1)&(mt>=30)&(mt<60)),('1 lepton, mT 60-90',(nl==1)&(mt>=60)&(mt<90)),('1 lepton, mT > 90',(nl==1)&(mt>=90)),('Z window, other lepton without jet',(m>80)&(m<100)&~oth),('>=2 leptons, other at a jet',(nl>=2)&oth)):
    print(f'{nm:38s}',' '.join(f'{lo}-{hi:g}: {100*float(comp[k].float().mean()):5.2f} % ({100*float((comp[k]&(e[k]<.35)).float().mean()):.2f}/{100*float((comp[k]&(e[k]>=.35)&(e[k]<.6)).float().mean()):.2f}/{100*float((comp[k]&(e[k]>=.6)).float().mean()):.2f})' for lo,hi in ((12,23),(23,26),(26,30),(30,35),(35,40),(40,50),(50,1e9)) for k in [g&free&(p>=lo)&(p<hi)] if int(k.sum())>500))
