"""Blind-spot search (background only). Held-out SM events that the structureless class calls rare (top 2e-3 in log r_V): describe those with the lowest perturbation-class composite
against those with the highest. Topologies that are over-represented at the bottom are candidates for something the generator cannot make."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data, synth, cmp2
from cats import masks, NAMES
torch.set_num_threads(2)
rs=sys.argv[1].split('+');L=sum(np.load(f'/workspace/runs/{r}/logr.npz')['bkg'].astype(np.float64) for r in rs)/len(rs)
x=np.load('ho_bkg.npy',mmap_mode='r');v=L[:,7];q=cmp2.lse(L[:,:7],np.zeros(7),.5)
frac=float(sys.argv[2]) if len(sys.argv)>2 else 2e-3
i=np.sort(np.argpartition(-v,int(frac*len(v)))[:int(frac*len(v))]);X=torch.from_numpy(np.array(x[i]));q=q[i];v=v[i]
c=data.clean(X);pt,eta,phi=c[:,3::3],c[:,4::3],c[:,5::3];on=pt>0
dl=torch.sqrt(synth.dr2(eta[:,:8],phi[:,:8],eta[:,:8],phi[:,:8]))+100*torch.eye(8);dl=torch.where(on[:,:8,None]&on[:,None,:8],dl,99.0);dj=torch.sqrt(synth.dr2(eta[:,:8],phi[:,:8],eta[:,8:],phi[:,8:]));dj=torch.where(on[:,:8,None]&on[:,None,8:],dj,99.0)
n=on[:,:8].sum(1);nj=on[:,8:].sum(1);inj=(dj.min(2).values<.4)&on[:,:8];soft=synth.Synth._soft(c);so=torch.sqrt((soft**2).sum(1))
F={'n_lep=1':n==1,'n_lep=2':n==2,'n_lep>=3':n>=3,'pair dR<0.2':dl.flatten(1).min(1).values<.2,'pair 0.2-0.4':(dl.flatten(1).min(1).values>=.2)&(dl.flatten(1).min(1).values<.4),'lepton at a jet':inj.any(1),'2 leptons at jets':inj.sum(1)>=2,'2 leptons at the same jet':((dj<.4)&on[:,:8,None]).sum(1).max(1).values>=2,
 '|eta_l|>2.1':((eta[:,:8].abs()>2.1)&on[:,:8]).any(1),'|eta_j|>2.5':((eta[:,8:].abs()>2.5)&on[:,8:]).any(1),'n_jet=0':nj==0,'n_jet>=4':nj>=4,'MET>60':c[:,0]>60,'MET>100':c[:,0]>100,'lepton>100':pt[:,:8].max(1).values>100,'HT>200':pt[:,8:].sum(1)>200,'|soft|>80':so>80,'|soft|>120':so>120,'soft lepton <8':((pt[:,:8]<8)&on[:,:8]).any(1),'jet pair dR<0.6':None}
dd=torch.sqrt(synth.dr2(eta[:,8:],phi[:,8:],eta[:,8:],phi[:,8:]))+100*torch.eye(10);dd=torch.where(on[:,8:,None]&on[:,None,8:],dd,99.0);F['jet pair dR<0.6']=dd.flatten(1).min(1).values<.6
o=np.argsort(q);k=len(o)//10;B,T=o[:k],o[-k:];print(f'{len(o)} rare SM events (top {frac:g} in r_V); perturbation composite: bottom 10 % below {q[o[k]]:.2f}, median {np.median(q):.2f}, top 10 % above {q[o[-k]]:.2f}')
print(f"{'feature':28s} {'all rare':>9s} {'bottom 10%':>11s} {'top 10%':>9s} {'bottom/all':>10s}")
for f,m in sorted(F.items(),key=lambda t:-float(t[1][B].float().mean()/(t[1].float().mean()+1e-4))): a,b,t=(float(m[z].float().mean()) for z in (slice(None),B,T));print(f'{f:28s} {a:9.3f} {b:11.3f} {t:9.3f} {b/(a+1e-4):10.2f}')
