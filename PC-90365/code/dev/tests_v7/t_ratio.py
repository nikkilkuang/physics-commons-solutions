"""core/ring by lepton pT and by e/p: real not-last leptons against synthetic families (independent of synth's own cone code); also the same table for v6."""
from common7 import *
import importlib.util
sp=importlib.util.spec_from_file_location('synth_v6','/workspace/scratch/v7/synth_v6.py'); v6=importlib.util.module_from_spec(sp); sp.loader.exec_module(v6)
raw=load(H>=35,3000000); S=synth.Synth(raw[:1500000],7); O=v6.Synth(raw[:1500000],7); real=raw[1500000:]
def table(e):
    c=blocks(data.clean,e,bs=100000); out=[]
    for i in range(0,len(c),50000):
        x=c[i:i+50000].numpy(); p,et,f=x[:,3::3],x[:,4::3],x[:,5::3]; on=p[:,:8]>0; la=np.where(on,np.arange(8),-1).max(1)
        de=et[:,:8,None]-et[:,None]; df=np.angle(np.exp(1j*(f[:,:8,None]-f[:,None]))); d=np.sqrt(de**2+df**2); d=np.where((p[:,None]>0),d,9.); d[:,np.arange(8),np.arange(8)]=9.
        q=on&(np.arange(8)[None]!=la[:,None])&(d[:,:,:8].min(2)>.4); dj=d[:,:,8:].min(2); j=d[:,:,8:].argmin(2); b,k=np.where(q); out.append(np.stack([p[b,k],dj[b,k],p[b,8+j[b,k]]/p[b,k]-1],1))
    return np.concatenate(out)
PB=[12,20,23,26,30,35,40,50,70,1e9]
def show(nm,t):
    s=f'{nm:9s}'
    for a,b in zip(PB[:-1],PB[1:]):
        q=(t[:,0]>=a)&(t[:,0]<b); A,B=(q&(t[:,1]<.05)).sum(),(q&(t[:,1]>=.05)&(t[:,1]<.1)).sum(); s+=f' | {A/max(B,1):5.2f} {100*(A+B)/max(q.sum(),1):4.1f}%'
    print(s,flush=True)
def showx(nm,t):
    XB=[.2,.35,.6,1,1.7,3,6,1e9]; s=f'{nm:9s}'
    for a,b in zip(XB[:-1],XB[1:]):
        q=(t[:,0]>=26)&(t[:,0]<35)&(t[:,2]>=a)&(t[:,2]<b); A,B=(q&(t[:,1]<.05)).sum(),(q&(t[:,1]>=.05)&(t[:,1]<.1)).sum(); s+=f' | {A/max(B,1):5.2f} ({A})'
    print(s,flush=True)
print('core/ring and share of leptons with a surviving jet in dR<0.1, by lepton pT',PB); T=[('real',table(real))]+[(f'{f} {n}',table(G.make(f,300000))) for f in ('A2','O2','O3','S') for n,G in (('v7',S),('v6',O))]
for n,t in T: show(n,t)
print('leptons 26-35 GeV, core/ring (n core) by e/p'); 
for n,t in T: showx(n,t)
