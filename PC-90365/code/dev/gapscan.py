"""Which real events of a held-out category get a LOW score, and why? For a LOCO run: features of the category's HO events, efficiency at 1e-4 (and 1e-3) in bins of each feature. Looks for topologies that the generator
cannot make (efficiency collapsing in a corner). Background only. usage: gapscan.py <id> <cat>"""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data, synth, cmp2
from cats import NAMES
torch.set_num_threads(2);i,c=sys.argv[1:3]
x=np.load('ho_bkg.npy',mmap_mode='r');h=np.load('h.npy');M=np.load('cats.npy')[h<30][:,NAMES.index(c)];X=torch.from_numpy(np.array(x[M]))
Z=np.load(f'/workspace/runs/loco/{i}.npz');s=cmp2.lse(Z['lc'].astype(np.float64),np.zeros(8),.5);b=np.sort(cmp2.lse(Z['lb'].astype(np.float64),np.zeros(8),.5))[::-1];n=int((~M).sum());T=[b[int(f*n)] for f in (1e-5,1e-4,1e-3)]
C=data.clean(X);pt,eta,phi=C[:,3::3],C[:,4::3],C[:,5::3];on=pt>0;L,Jt=on[:,:8],on[:,8:];d=torch.sqrt(synth.dr2(eta,phi,eta,phi))+99*(~(on[:,:,None]&on[:,None])).float()+99*torch.eye(18)[None]
lj,ll,jj=d[:,:8,8:].amin((1,2)),d[:,:8,:8].amin((1,2)),d[:,8:,8:].amin((1,2));R=lambda v:torch.where(v>50,torch.tensor(float('nan')),v)
soft=synth.Synth._soft(C);so=torch.sqrt((soft**2).sum(1));ht=pt[:,8:].sum(1);ls=torch.sort(torch.where(L,pt[:,:8],torch.tensor(1e9)),1).values
surv=((d[:,:8,8:]<.4)).any(2)&L;F={'leptons':L.sum(1).float(),'jets':Jt.sum(1).float(),'leptons with a jet in 0.4':surv.sum(1).float(),'min dR lepton-jet':R(lj),'min dR lepton-lepton':R(ll),'min dR jet-jet':R(jj),'soft term':so,'MET':C[:,0],'HT':ht,'softest lepton pT':ls[:,0],
 'hardest lepton pT':pt[:,:8].max(1).values,'max |eta| lepton':(eta[:,:8].abs()*L).max(1).values,'max |eta| jet':torch.where(Jt.any(1),(eta[:,8:].abs()*Jt).max(1).values,torch.tensor(float('nan'))),'softest jet pT':torch.where(Jt.any(1),torch.where(Jt,pt[:,8:],torch.tensor(1e9)).min(1).values,torch.tensor(float('nan')))}
print(f'{i}: {len(s)} events, efficiency at 1e-5/1e-4/1e-3: '+' / '.join('%.1f %%'%(100*(s>t).mean()) for t in T))
for k,v in F.items():
    v=v.numpy();g=np.isfinite(v);u=np.unique(v[g])
    e=[-.5,.5,1.5,2.5,3.5,4.5,5.5,7.5,20] if len(u)<12 else np.unique(np.quantile(v[g],[0,.02,.05,.1,.25,.5,.75,.9,.95,.98,1]));e=np.array(e,float);e[-1]+=1e-6;o=[]
    for lo,hi in zip(e[:-1],e[1:]):
        q=g&(v>=lo)&(v<hi)
        if q.sum()>=15: o.append(f'[{lo:.2f},{hi:.2f}) n{q.sum()}: '+'/'.join('%.0f'%(100*(s[q]>t).mean()) for t in T))
    print(f'  {k}: '+' | '.join(o)+(f' | none n{(~g).sum()}: '+'/'.join('%.0f'%(100*(s[~g]>t).mean()) for t in T) if (~g).sum()>=15 else ''))
