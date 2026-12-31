"""What the 1e-5 budget is spent on: composition of the top held-out + fit background events for several composites."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, suite, data
from synth import FAMILIES
def pm(l,a):
    if a==0: return l.mean(1)
    m=(a*l).max(1,keepdims=True);return (m[:,0]+np.log(np.exp(a*l-m).mean(1)))/a
rid=sys.argv[1]
lb=np.load(f'/workspace/runs/{rid}/logr.npz')['bkg'].astype(np.float64);xb=np.load('ho_bkg.npy',mmap_mode='r')
def desc(x):
    x=data.clean(torch.from_numpy(np.array(x)));pt,eta,phi=x[:,0::3],x[:,1::3],x[:,2::3]
    lp,le,lf=pt[:,1:9],eta[:,1:9],phi[:,1:9];jp,je,jf=pt[:,9:],eta[:,9:],phi[:,9:]
    d=torch.sqrt((le[:,:,None]-je[:,None])**2+data.wrap(lf[:,:,None]-jf[:,None])**2);d[~((lp[:,:,None]>0)&(jp[:,None]>0))]=9
    dl=torch.sqrt((le[:,:,None]-le[:,None])**2+data.wrap(lf[:,:,None]-lf[:,None])**2);dl[~((lp[:,:,None]>0)&(lp[:,None]>0))]=9;dl[:,range(8),range(8)]=9
    iso=(lp>0)&(d.amin(2)>0.4)&(dl.amin(2)>0.2)
    return dict(nl=(lp>0).sum(1).numpy(),niso=iso.sum(1).numpy(),nj=(jp>0).sum(1).numpy(),met=pt[:,0].numpy(),lt=lp.sum(1).numpy(),ht=jp.sum(1).numpy())
for a in (0,0.25,0.5,1,2):
    s=pm(lb,a);o=np.sort(np.argsort(-s)[:40]);o=o[np.argsort(-s[o])];d=desc(xb[np.sort(o)])
    print(f'alpha {a}: top40 HO: n_iso>=3 {np.mean(d["niso"]>=3):.2f} n_iso==2 {np.mean(d["niso"]==2):.2f} n_l>=4 {np.mean(d["nl"]>=4):.2f} n_l>=5 {np.mean(d["nl"]>=5):.2f} n_l==1 {np.mean(d["nl"]==1):.2f} n_l==2 {np.mean(d["nl"]==2):.2f} nj>=5 {np.mean(d["nj"]>=5):.2f} MET>150 {np.mean(d["met"]>150):.2f} HT>500 {np.mean(d["ht"]>500):.2f} median LT {np.median(d["lt"]):.0f} HT {np.median(d["ht"]):.0f} MET {np.median(d["met"]):.0f}')
