"""Closure of the hidden-jet model on leptons that are NOT last (all their jets are stored): half A gives the ratio core/ring, half B is treated as if its core jets were not stored."""
from common7 import *
from synth import *
raw=load(H>=35); c=blocks(data.clean,raw); del raw
c=c[(c[:,3:27:3]>0).sum(1)>=2]
last,cell,ctx,p,ex,d2,a,cc,rot=blocks(lepton_cones,c); print('cones',len(p),'not last',int((~last).sum()))
g=torch.Generator().manual_seed(3); half=torch.rand(len(p),generator=g)<.5
nc_=len(CONE_EX)+1; kx=cell*nc_+torch.bucketize(ex/p,CONE_EX)
core,ring,none=d2<HIDE2,(d2>=HIDE2)&(d2<.01),d2>.16
ref=~last&half; tst=~last&~half
nc,nr=(torch.bincount(kx[q&ref],minlength=16*nc_) for q in (core,ring)); ratio=torch.where(nc>0,(nc+.5)/(nr+.5),0.)
A=torch.where(ring&tst)[0]; B=torch.where((core|none)&tst)[0]
nctx=16*(len(CONE_SOFT)+1)*3*(len(CONE_MT)+1)
want=torch.bincount(ctx[A],ratio[kx[A]].double(),minlength=nctx); nB=torch.bincount(ctx[B],minlength=nctx); share=(want/nB.clamp(min=1))
print('share > 1 in',int((share>1).sum()),'of',int((nB>0).sum()),'bins; expected hidden',float(want.sum()),' after clipping',float((share.clamp(max=1)*nB).sum()),' true core jets',int(core[tst].sum()))
A=A[torch.argsort(ctx[A],stable=True)]; w=ratio[kx[A]].double(); cum=torch.cumsum(w,0)
q=torch.rand(len(B),generator=g)<share[ctx[B]]; T=B[q]; k=ctx[T]
i=torch.searchsorted(cum,(torch.cumsum(want,0)-want)[k]+torch.rand(len(T),generator=g).double()*want[k],right=True); i=A[i.clamp(max=len(A)-1)]
pe=torch.maximum(ex[i],.201*p[T]); tr=torch.where(core&tst)[0]
softbin=(ctx//15)%13; mtbin=ctx%5
def cmp(name,x,y,edges):
    hx=torch.histc(torch.bucketize(x,torch.tensor(edges)).float(),len(edges)+1,-.5,len(edges)+.5); hy=torch.histc(torch.bucketize(y,torch.tensor(edges)).float(),len(edges)+1,-.5,len(edges)+.5)
    print(f'  {name:18s} edges {edges}\n     predicted',[int(v) for v in hx],'\n     true     ',[int(v) for v in hy],'\n     ratio    ',[round(float(u/v),2) if v>0 else None for u,v in zip(hx,hy)])
sg=lambda t,lo,hi: t[(cell[t]>=lo)&(cell[t]<hi)]
for nm,lo,hi in (('single, p < 23',0,3),('single, 23-30',3,5),('single, 30-50',5,8),('single, > 50',8,11),('close pairs',11,16)):
    a1=(cell[T]>=lo)&(cell[T]<hi); a2=(cell[tr]>=lo)&(cell[tr]<hi)
    print(nm,'predicted',int(a1.sum()),'true',int(a2.sum()))
    cmp('excess GeV',pe[a1],ex[tr][a2],[5.,8.,12.,18.,25.,35.,50.,80.]); cmp('soft bin',softbin[T][a1].float(),softbin[tr][a2].float(),[1.5,3.5,5.5,7.5,8.5,9.5,10.5,11.5]); cmp('mT bin',mtbin[T][a1].float(),mtbin[tr][a2].float(),[.5,1.5,2.5,3.5])
