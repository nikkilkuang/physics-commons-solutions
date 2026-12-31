"""The auditor's test on trained trial networks: put the stored jet of ONE isolated lepton of anomalous events at `ratio` x its pT (it then survives the cleaning); how many still pass?
usage: isojet6.py name=run1+run2+... [...]"""
import sys,os;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, json, nets, trainlib, cmp2, data
torch.set_num_threads(int(os.environ.get('THREADS','2')))
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('h.npy');z=np.array(x[np.where(h<30)[0]]);nl=(z[:,3:27:3]>0).sum(1);w=lambda d:(d+np.pi)%(2*np.pi)-np.pi
def geo(z):
    lp,le,lf=z[:,3:27:3].astype(np.float64),z[:,4:27:3].astype(np.float64),z[:,5:27:3].astype(np.float64);jp,je,jf=z[:,27::3].astype(np.float64),z[:,28::3].astype(np.float64),z[:,29::3].astype(np.float64)
    d=np.hypot(le[:,:,None]-je[:,None],w(lf[:,:,None]-jf[:,None]));d[~((lp[:,:,None]>0)&(jp[:,None]>0))]=9;return lp,le,lf,jp,je,jf,d
def shift(z,ratio,rng,pmin):                          # one copied isolated lepton above pmin at random
    lp,le,lf,jp,je,jf,d=geo(z);lsum=((d<.1)*lp[:,:,None]).sum(1);cp=(d<.05)&(jp[:,None]>0)&(jp[:,None]<1.2*lsum[:,None])&(jp[:,None]<1.2*lp[:,:,None])&(lp[:,:,None]>=pmin);near=((d<.4)&(jp[:,None]>0)).sum(2);c=cp&(near==1)[:,:,None]
    q=np.where(c.any((1,2)))[0];pick=[];
    for t in q: k=np.argwhere(c[t]);pick.append(k[rng.integers(len(k))])
    i=np.array(pick);e=z[q].copy();e[np.arange(len(q)),27+3*i[:,1]]=(ratio*lp[q,i[:,0]]).astype(np.float32);o=np.argsort(-e[:,27::3],1,kind='stable');J=e[:,27:].reshape(len(e),10,3);e[:,27:]=np.take_along_axis(J,o[:,:,None],1).reshape(len(e),30);return z[q],e
R=dict(s.split('=') for s in sys.argv[1:]);SUI='/workspace/scratch/'
S={}
for n,spec in R.items():
    N=[];lb=0
    for r in spec.split('+'):
        a=torch.load(f'/workspace/runs/{r}/net.pt',weights_only=False);cls=a['args']['classes'].split(',');net=nets.SetNet(len(cls)+1,**json.loads(a['args']['kw']));net.load_state_dict(a['state']);N.append(net.eval());lb=lb+np.load(f'/workspace/runs/{r}/logr.npz')['bkg'].astype(np.float64)
    c=np.zeros(len(cls));s=np.sort(cmp2.lse(lb/len(N),c,.5))[::-1];S[n]=(lambda X,N=N,c=c:cmp2.lse(sum(trainlib.logratios(m,X) for m in N)/len(N),c,.5),[s[20],s[201],s[2017]])
for ratio in (1.25,1.5):
    for pmin in (12,30):
        for nm,e in [(f'suite {k}',np.array(np.load(f'{SUI}suite_{k}.npy',mmap_mode='r')[:40000])) for k in ('A1','A2','A3','O2')]+[('REAL HO, >=3 leptons',z[nl>=3])]:
            o,v=shift(e,ratio,np.random.default_rng(1),pmin);out=[]
            for n,(f,T) in S.items():
                p,q=f(o),f(v);out.append(f'{n}: '+' '.join('%.3g -> %.3g %%'%(100*(p>t).mean(),100*(q>t).mean()) for t in T[:2])+f' (median change {np.median(q-p):+.2f})')
            print(f'jet at {ratio} x pT, lepton above {pmin} GeV | {nm} ({len(o)}) | 1e-5, 1e-4 | '+' | '.join(out),flush=True)
