"""loco.py --cat Z: trains the recipe (one network) and the pilot AE without one SM category; efficiency for the category in HO."""
import sys,time,json,os,argparse;sys.path.insert(0,'/workspace/code');sys.path.insert(0,'/task/reference')
ap=argparse.ArgumentParser();ap.add_argument('--id',default='');ap.add_argument('--cat',required=True);ap.add_argument('--seed',type=int,default=1000);ap.add_argument('--steps',type=int,default=8000);ap.add_argument('--threads',type=int,default=4);ap.add_argument('--gen',default='v7')
a=ap.parse_args()
if a.gen=='v5':                                    # contrast runs with the previous generator
    import importlib.util
    sp=importlib.util.spec_from_file_location('synth','/workspace/code/dev/old_generators/synth_v5.py');sys.modules['synth']=importlib.util.module_from_spec(sp);sp.loader.exec_module(sys.modules['synth'])
import numpy as np, torch
import train as AE
torch.set_num_threads(a.threads)
import data, nets, trainlib, cmp2, suite, synth
from cats import NAMES, zall
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('h.npy');ho,va,fit=data.parts(h);M=np.load('zall.npy')[:,0]>0 if a.cat=='ZALL' else np.load('cats.npy')[:,NAMES.index(a.cat)]
P=lambda s:print(s,flush=True);cls='A1,A2,A3,O2,O3,S,K,V'.split(',')
G=lambda m:torch.from_numpy(np.ascontiguousarray(x[m]))
if a.cat in ('Z','ZALL') and a.gen!='v5':        # activity around single leptons from the complete FIT part (plan.md section 8, v6)
    ACT=synth.blocks(synth.lepton_activity,G(fit));trainlib.Synth=lambda raw,seed:synth.Synth(raw,seed,activity=ACT);P(f'activity pool from the complete FIT part: {len(ACT)} leptons')
xf,xv=G(fit&~M),G(va&~M);B,C=np.ascontiguousarray(x[ho&~M]),np.ascontiguousarray(x[ho&M]);P(f'{a.cat}: fit {len(xf)} va {len(xv)} ho rest {len(B)} category {len(C)}')
t=time.time();torch.manual_seed(a.seed);n=nets.SetNet(9,d=64,h=96,top=(256,128))
hist=trainlib.fit(n,xf,xv,cls,a.steps,seed=a.seed,log=P);wall=time.time()-t
lb,lc=trainlib.logratios(n,B),trainlib.logratios(n,C)
S={}
S['D a=0.5']=(cmp2.lse(lb,np.zeros(8),.5),cmp2.lse(lc,np.zeros(8),.5));S['D a=1']=(cmp2.lse(lb,np.zeros(8),1),cmp2.lse(lc,np.zeros(8),1))
S['perturbation classes only a=0.5']=(cmp2.lse(lb[:,:7],np.zeros(7),.5),cmp2.lse(lc[:,:7],np.zeros(7),.5));S['structureless class only']=(lb[:,7],lc[:,7])
fi=np.where(fit&~M)[0];xt=np.ascontiguousarray(x[np.sort(np.random.default_rng(a.seed).permutation(fi)[:1800000])])
z=np.log1p(np.clip(xt[:500000],0,None));z[:,1::3]=xt[:500000,1::3];z[:,2::3]=xt[:500000,2::3];torch.manual_seed(a.seed)
m=AE.AE([57,32,8],pre=AE.Pre(z.mean(0),z.std(0)+1e-3));AE.train(m,xt,np.ascontiguousarray(x[va&~M])[:200000],8,2048,2e-3,a.seed,lambda s:None);torch.set_num_threads(a.threads)
@torch.no_grad()
def sc(X): return np.concatenate([m(torch.from_numpy(X[j:j+262144])).numpy() for j in range(0,len(X),262144)]).astype(np.float64)
S['pilot AE']=(sc(B),sc(C));S['pT sum']=(B[:,0::3].sum(1),C[:,0::3].sum(1))
rng=np.random.default_rng(5);res={}
for k,(b,c) in S.items():
    r={}
    for f in (1e-5,1e-4,1e-3):
        t0=np.sort(b)[::-1][int(f*len(b))];top=np.sort(b)[::-1][:int(20*f*len(b))+200];cs=np.sort(c)
        bs=[]
        for _ in range(300):
            w=np.cumsum(rng.poisson(1,len(top)));q=top[min(np.searchsorted(w,int(f*len(b)),side='right'),len(top)-1)];p=(len(cs)-np.searchsorted(cs,q,side='right'))/len(cs);bs.append(rng.binomial(len(cs),p)/len(cs))
        r[f'{f:.0e}']=(round(100*float((c>t0).mean()),4),round(100*float(np.std(bs)),4))
    res[k]=r;P(f"{a.cat} {k:34s} "+' '.join(f"TPR@{f}: {v[0]:.4g} ± {v[1]:.2g} %" for f,v in r.items()))
suite.record_trial('/workspace/trials.jsonl',{'suite':'held-out SM category','generator':a.gen,'status':'validation','time':time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime()),'id':a.id or f'LOCO-{a.cat}','family':'D','seed':a.seed,'category':a.cat,'n_category_heldout':len(C),'val_ce':hist[-1][2],'train_wall_s':round(wall),'cores':a.threads,'tpr_percent':res,'note':'validation only, not used for selection'})
os.makedirs('/workspace/runs/loco',exist_ok=True);np.savez(f'/workspace/runs/loco/{a.id or a.cat}.npz',lb=lb[np.argpartition(-S['D a=0.5'][0],5000)[:5000]].astype(np.float32),lc=lc.astype(np.float32))
if a.cat=='ZALL':                                     # pairs without / with a jet that survives the cleaning (excess < 0.45 pT) at exactly one lepton, 86-96 GeV; same mix of the softer lepton's pT
    z=np.load('zall.npy')[ho&M];b,c=S['D a=0.5'];st,pl,mw=z[:,1],z[:,2],z[:,3]>0;bins=np.digitize(pl,[15,20,25,30,40]);out={}
    for f in (1e-5,1e-4,1e-3):
        t0=np.sort(b)[::-1][int(f*len(b))];pas=c>t0;q1=mw&(st==1);n1=np.bincount(bins[q1],minlength=6);e0=np.array([pas[mw&(st==0)&(bins==k)].mean() if (mw&(st==0)&(bins==k)).any() else 0 for k in range(6)])
        p1=pas[q1].mean();out[f'{f:.0e}']=dict(with_jet=[round(100*float(p1),3),round(100*float((p1*(1-p1)/q1.sum())**.5),3)],without_jet_same_pt_mix=round(100*float((n1*e0).sum()/n1.sum()),3),n_with=int(q1.sum()),n_without=int((mw&(st==0)).sum()))
    P('ZALL, generator '+a.gen+': '+json.dumps(out));json.dump(out,open(f'/workspace/runs/loco/{a.id}_activity.json','w'),indent=1)
