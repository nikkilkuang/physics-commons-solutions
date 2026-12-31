"""Closure of Synth.complete itself: half of the 2-lepton events lose their last lepton (its pT goes to MET), so that the other lepton becomes the last one, and the storage rule hides its core jets. complete() must give them back."""
from common7 import *
from synth import *
raw=load(H>=35); q=(raw[:,3:27:3]>0).sum(1)>=2; act=blocks(lepton_activity,raw); raw=raw[q]; c=blocks(data.clean,raw)
g=torch.Generator().manual_seed(2); r=torch.rand(len(c),generator=g); two=(c[:,3:27:3]>0).sum(1)==2
P,E_,F_=c[:,3:27:3],c[:,4:27:3],c[:,5:27:3]; i0=torch.where(P>0,torch.arange(8),9).min(1).values.clamp(max=7); i1=last_lepton(c[:,3::3]); nn=torch.arange(len(c)); far=((E_[nn,i0]-E_[nn,i1])**2+data.wrap(F_[nn,i0]-F_[nn,i1])**2)>.16
B=two&far&(r<.5); a,b=c[~B],c[B].clone(); n=torch.arange(len(b)); l=last_lepton(b[:,3::3]); pl,fl=b[n,3+3*l].clone(),b[n,5+3*l].clone()
mx,my=b[:,0]*torch.cos(b[:,2])+pl*torch.cos(fl),b[:,0]*torch.sin(b[:,2])+pl*torch.sin(fl)
de=b[n,4+3*l]; 
b[:,0],b[:,2]=torch.sqrt(mx*mx+my*my),torch.atan2(my,mx); b[n,3+3*l]=0; b[n,4+3*l]=0; b[n,5+3*l]=0
truth=b.clone(); hid=blocks(storage_rule,b)
S=Synth.__new__(Synth); S.g=torch.Generator().manual_seed(9); S.activity=act
x=torch.cat([hid,a]); y=S.complete(x.clone()); y=y[:len(b)]
def jet(z):
    p,e,f=z[:,3::3],z[:,4::3],z[:,5::3]; m=torch.arange(len(z)); la=last_lepton(p); d=(e[:,8:]-e[m,la][:,None])**2+data.wrap(f[:,8:]-f[m,la][:,None])**2; d=torch.where(p[:,8:]>0,d,9.); v,j=d.min(1); mt=torch.sqrt((2*p[m,la]*z[:,0]*(1-torch.cos(z[:,2]-f[m,la]))).clamp(min=0))
    return p[m,la],torch.sqrt(v),torch.where(v<.0025,p[m,8+j]-p[m,la],-1.),mt
p,dt,et,mt=jet(truth); _,dp,ep,_=jet(y); print('pseudo single-lepton events',len(b),'true core jets',int((et>=0).sum()),'restored',int((ep>=0).sum()))
s=soft_term(hid); m=torch.arange(len(b)); la=last_lepton(hid[:,3::3]); f=hid[m,5+3*la]; sp=s[:,0]*torch.cos(f)+s[:,1]*torch.sin(f)
for nm,v,E in (('lepton pT',p,[23,26,30,35,40,50,70]),('mT',mt,[20,40,60,80,100]),('soft along',sp,[-30,-10,0,10,20,30,45,70])):
    k=torch.bucketize(v,torch.tensor(E,dtype=torch.float)); print(f'{nm:10s}',E,'\n   true    ',[int(((k==i)&(et>=0)).sum()) for i in range(len(E)+1)],'\n   restored',[int(((k==i)&(ep>=0)).sum()) for i in range(len(E)+1)],'\n   of      ',[int((k==i).sum()) for i in range(len(E)+1)])
E=torch.tensor([.2,.35,.6,1.,1.7,3.,6.]); 
for lo,hi in ((23,30),(30,40),(40,60),(60,1e9)):
    q=(p>=lo)&(p<hi); print(f'pT {lo}-{hi} e/p bins {E.tolist()}: true',[int(v) for v in torch.histc(torch.bucketize((et/p)[q&(et>=0)],E).float(),8,-.5,7.5)],'restored',[int(v) for v in torch.histc(torch.bucketize((ep/p)[q&(ep>=0)],E).float(),8,-.5,7.5)])
print('offset quantiles true',torch.quantile(dt[et>=0],torch.tensor([.1,.5,.9])).tolist(),'restored',torch.quantile(dp[ep>=0],torch.tensor([.1,.5,.9])).tolist())
# events where both agree on having a jet: is the restored one where the balance needs it?
