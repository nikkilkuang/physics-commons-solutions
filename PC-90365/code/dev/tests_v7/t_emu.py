"""Flavour symmetry (reviewer's test, own code): in e-mu events the electron is never last, so all its jets are stored; after complete() the muon must have as many core jets as the electron."""
from common7 import *
from synth import *
raw=load(H>=35); c=blocks(data.clean,raw); S=Synth.__new__(Synth); S.g=torch.Generator().manual_seed(9); S.activity=blocks(lepton_activity,raw); del raw
y=S.complete(c.clone()); print(synth.__file__,'share',round(len(S.completed)/len(c),4))
q=((c[:,3:15:3]>0).sum(1)==1)&((c[:,15:27:3]>0).sum(1)==1); z=y[q]
def near(z,k):
    d=(z[:,28::3]-z[:,k+1][:,None])**2+data.wrap(z[:,29::3]-z[:,k+2][:,None])**2; return torch.where(z[:,27::3]>0,d,9.).amin(1).sqrt()
de,dm=near(z,3),near(z,15); far=((z[:,4]-z[:,16])**2+data.wrap(z[:,5]-z[:,17])**2)>.16
for lo,hi in ((12,1e9),(12,23),(23,30),(30,40),(40,60),(60,1e9)):
    a,b=far&(z[:,3]>=lo)&(z[:,3]<hi),far&(z[:,15]>=lo)&(z[:,15]<hi); f=lambda d,m,u,v:100*float(((d>=u)&(d<v)&m).sum())/int(m.sum())
    print(f'pT {lo}-{hi:g}: electron n {int(a.sum())} core {f(de,a,0,.05):.1f} % ring {f(de,a,.05,.1):.1f} % | muon n {int(b.sum())} core {f(dm,b,0,.05):.1f} % ring {f(dm,b,.05,.1):.1f} %')
