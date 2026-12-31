"""SM categories defined by reconstructed objects (after overlap cleaning), used as held-out pseudo-anomalies. Background only."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data, synth
def masks(x):
    c=data.clean(x);pt,eta,phi=c[:,3::3],c[:,4::3],c[:,5::3];on=pt[:,:8]>0
    d=synth.dr2(eta[:,:8],phi[:,:8],eta[:,8:],phi[:,8:]);nj=((d<0.16)&(pt[:,None,8:]>0)).any(2)
    l=synth.dr2(eta[:,:8],phi[:,:8],eta[:,:8],phi[:,:8])+100*torch.eye(8)[None];nl=((l<0.04)&(pt[:,None,:8]>0)).any(2)
    iso=on&~nj&~nl;ne,nm=iso[:,:4].sum(1),iso[:,4:].sum(1);njet=(pt[:,8:]>0).sum(1)
    p=pt[:,:8]*iso;e,f=eta[:,:8],phi[:,:8]
    m2=2*p[:,:,None]*p[:,None]*(torch.cosh((e[:,:,None]-e[:,None]).clamp(-10,10))-torch.cos(f[:,:,None]-f[:,None]));m=torch.sqrt(m2.clamp(min=0))
    sf=torch.zeros(8,8,dtype=torch.bool);sf[:4,:4]=True;sf[4:,4:]=True;sf&=~torch.eye(8,dtype=torch.bool)
    Z=((m>81)&(m<101)&sf[None]).any(2).any(1)
    col=((l<0.04)&(pt[:,None,:8]>0)&on[:,:,None]).any(2).any(1)
    return torch.stack([Z,(ne>=1)&(nm>=1),(ne+nm)>=3,njet>=6,col,x[:,0]>100,pt[:,:8].max(1).values>100,pt[:,8:].sum(1)>300],1)
def zall(x):
    """[N,4]: same-flavour pair with 81 < m < 101 GeV in an event with exactly two leptons (any isolation) | jets at the leptons after cleaning: 0 none, 1 one lepton with a jet of excess < 0.45 pT,
    2 anything else | pT of the softer lepton | 86 < m < 96"""
    c=data.clean(x);pt,eta,phi=c[:,3::3],c[:,4::3],c[:,5::3];on=pt[:,:8]>0;r=torch.arange(len(c));a=torch.where(on,torch.arange(8),9).min(1).values.clamp(max=7);b=torch.where(on,torch.arange(8),-1).max(1).values.clamp(min=0)
    m=torch.sqrt((2*pt[r,a]*pt[r,b]*(torch.cosh((eta[r,a]-eta[r,b]).clamp(-10,10))-torch.cos(phi[r,a]-phi[r,b]))).clamp(min=0));z=(on.sum(1)==2)&((a<4)==(b<4))&(m>81)&(m<101)
    d=synth.dr2(eta[:,:8],phi[:,:8],eta[:,8:],phi[:,8:]);near=(d<.16)&(pt[:,None,8:]>0)&on[:,:,None];ex=torch.where(near,pt[:,None,8:]-1.45*pt[:,:8,None],torch.tensor(-1.));nl=near.any(2);hard=(ex>0).any(2)
    st=torch.where(~nl.any(1),0,torch.where((nl.sum(1)==1)&(near.sum((1,2))==1)&~hard.any(1),1,2));return torch.stack([z.float(),st.float(),torch.minimum(pt[r,a],pt[r,b]),((m>86)&(m<96)).float()],1)
NAMES=['Z','EMU','3L','6J','COLL','HMET','HLEP','HHT']   # the last three: MET > 100, hardest lepton > 100, jet pT sum > 300 GeV
if __name__=='__main__':
    torch.set_num_threads(4);x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('h.npy');out=[]
    for i in range(0,len(x),200000): out.append(masks(torch.from_numpy(np.array(x[i:i+200000]))))
    Zp=torch.cat([zall(torch.from_numpy(np.array(x[i:i+200000]))) for i in range(0,len(x),200000)]).numpy();np.save('zall.npy',Zp)
    M=torch.cat(out).numpy();np.save('cats.npy',M);ho,va,fit=data.parts(h)
    q=(Zp[:,0]>0)&(Zp[:,3]>0);print('ZALL all',int((Zp[:,0]>0).sum()),'HO',int((Zp[ho,0]>0).sum()),'86-96 HO by jet class',np.bincount(Zp[ho&q,1].astype(int)))
    for j,n in enumerate(NAMES): print(n,'all',M[:,j].sum(),'frac %.2e'%M[:,j].mean(),'HO',M[ho,j].sum(),'FIT',M[fit,j].sum())
