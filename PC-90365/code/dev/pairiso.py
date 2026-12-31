"""Background only: is a lepton pair of independent origin suppressed at small dR (does the isolation of the data set count the other lepton)?"""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data, synth
torch.set_num_threads(3)
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('h.npy');fit=h>=35
raw=torch.from_numpy(np.array(x[np.where(fit)[0]]));lp=raw[:,3:27:3];n=(lp>0).sum(1);raw=raw[n>=2];n=n[n>=2]
c=synth.blocks(data.clean,raw);pt,eta,phi=c[:,3::3],c[:,4::3],c[:,5::3];on=pt[:,:8]>0
d=torch.sqrt(synth.dr2(eta[:,:8],phi[:,:8],eta[:,:8],phi[:,:8]));up=on[:,:,None]&on[:,None]&(torch.triu(torch.ones(8,8),1)>0)
e,i,j=torch.where(up);dr=d[e,i,j];pa,pb=pt[e,i],pt[e,j];lo,hi=torch.minimum(pa,pb),torch.maximum(pa,pb);emu=(i<4)&(j>=4);sf=~emu
# jets that are not at the pair: count jets with dR>0.5 from both leptons
dj=torch.sqrt(synth.dr2(eta[:,:8],phi[:,:8],eta[:,8:],phi[:,8:]));far=((dj[e,i]>0.5)&(dj[e,j]>0.5)&(pt[e,8:]>0)).sum(1);met=c[e,0]
# any other opposite lepton pair with a Z mass (third lepton)
def m2(a,b): return 2*pt[e,a]*pt[e,b]*(torch.cosh(eta[e,a]-eta[e,b])-torch.cos(phi[e,a]-phi[e,b]))
edges=[0,.05,.1,.15,.2,.25,.3,.35,.4,.45,.5,.6,.7,.8,1.0,1.3]
def row(nm,k):
    out=[]
    for a,b in zip(edges[:-1],edges[1:]):
        q=k&(dr>=a)&(dr<b);out.append('%.2g-%.2g: %d (%.0f)'%(a,b,int(q.sum()),float(q.sum())/(np.pi*(b*b-a*a))))
    print(nm,'| dR bin: pairs (per unit area)',' '.join(out),flush=True)
row('emu, softer>20, >=2 far jets, MET>30',emu&(lo>20)&(far>=2)&(met>30))
row('emu, softer>20, any',emu&(lo>20))
row('emu, softer 12-20, >=2 far jets',emu&(lo>12)&(lo<=20)&(far>=2))
row('emu, softer 5-12, >=2 far jets',emu&(lo<=12)&(far>=2))
row('sf, softer>20, >=2 far jets, MET>30',sf&(lo>20)&(far>=2)&(met>30))
# third leptons: pairs of a lepton with one of the Z leptons
three=n>=3
z=torch.zeros(len(c),dtype=torch.bool);mm=torch.sqrt(m2(i,j).clamp(min=0));zz=sf&(mm>80)&(mm<102);zi=torch.zeros(len(c),8,dtype=torch.bool);zi[e[zz],i[zz]]=True;zi[e[zz],j[zz]]=True
inz=zi[e,i]!=zi[e,j]
row('3 leptons with Z pair: third lepton with a Z lepton',three[e]&inz)
row('3 leptons with Z pair, third>12',three[e]&inz&(lo>12))
# ratio softer/harder for close pairs
for a,b in ((0,.1),(.1,.2),(.2,.3),(.3,.4),(.4,.5),(.5,.7)):
    k=(dr>=a)&(dr<b)&(hi>25);q=(lo/hi)[k];print(f'dR {a}-{b}: n {int(k.sum())} softer/harder: '+' '.join('%.2f'%v for v in torch.quantile(q,torch.tensor([.05,.25,.5,.75,.95]))))
