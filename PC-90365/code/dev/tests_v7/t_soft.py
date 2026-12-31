"""Soft-term component along the last lepton before and after the completion; for comparison events whose last lepton has its jet stored (0.05-0.4)."""
from common7 import *
from synth import *
raw=load(H>=35,2000000); c=blocks(data.clean,raw); S=synth.Synth(raw,11); x=S.x
def along(x):
    pt,eta,phi=x[:,3::3],x[:,4::3],x[:,5::3]; r,l=torch.arange(len(x)),last_lepton(pt)
    s=blocks(soft_term,x); f=phi[r,l]; d=(eta[:,8:]-eta[r,l][:,None])**2+data.wrap(phi[:,8:]-f[:,None])**2; d=torch.where(pt[:,8:]>0,d,9.).amin(1)
    return s[:,0]*torch.cos(f)+s[:,1]*torch.sin(f), -s[:,0]*torch.sin(f)+s[:,1]*torch.cos(f), pt[r,l], d, torch.sqrt(2*pt[r,l]*x[:,0]*(1-torch.cos(x[:,2]-f)))
a0,b0,p,d0,mt=along(c); a1,b1,_,d1,_=along(x)
comp=torch.zeros(len(x),dtype=torch.bool); comp[S.completed]=True
E=torch.tensor([-70.,-45.,-30.,-20.,-10.,0.,10.,20.,30.,45.,70.])
def row(nm,v,q): 
    h=torch.histc(torch.bucketize(v[q],E).float(),12,-.5,11.5); print(f'  {nm:44s} n {int(q.sum()):8d} '+' '.join(f'{100*float(u)/max(int(q.sum()),1):6.2f}' for u in h))
print('edges',E.tolist())
for lo,hi in ((12,23),(23,30),(30,40),(40,60),(60,1e9)):
    q=(p>=lo)&(p<hi); print(f'last lepton p {lo}-{hi}: completed {100*float(comp[q].float().mean()):.1f} %')
    row('along, as stored, no jet stored near it',a0,q&(d0>.16)); row('along, after completion (same events)',a1,q&(d0>.16)); row('along, jet stored at 0.05-0.4',a0,q&(d0<.16)); row('across, after completion',b1,q&(d0>.16))
    row('along, completed events only, before',a0,q&comp); row('along, completed events only, after',a1,q&comp); row('along, events not completed',a1,q&~comp&(d0>.16))
