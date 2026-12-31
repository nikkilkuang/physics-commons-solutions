"""Development driver: trains one configuration of family B/C on FIT, evaluates J on HO, appends to trials.jsonl."""
import sys,time,json,os,argparse;sys.path.insert(0,'/workspace/code')
ap=argparse.ArgumentParser()
ap.add_argument('--id',required=True);ap.add_argument('--net',default='set');ap.add_argument('--steps',type=int,default=4000)
ap.add_argument('--bs',type=int,default=8192);ap.add_argument('--lr',type=float,default=3e-3);ap.add_argument('--wd',type=float,default=1e-4)
ap.add_argument('--seed',type=int,default=1000);ap.add_argument('--threads',type=int,default=4)
ap.add_argument('--classes',default='A1,A2,A3,O2,O3,S,K');ap.add_argument('--kw',default='{}');ap.add_argument('--fitkw',default='{}')
ap.add_argument('--note',default='');ap.add_argument('--fitfrac',type=float,default=1.0);ap.add_argument('--family',default='C');ap.add_argument('--fresh',type=int,default=0)   # 1: rotated split, held-out third never used for a decision
a=ap.parse_args()
if a.fresh: os.environ['L1AD_SUITE']='/workspace/scratch/fresh'
import numpy as np, torch
torch.set_num_threads(a.threads)
import data, suite, nets, trainlib
if a.fresh: data.parts=lambda h:((h>=65)&(h<95),h>=95,h<65)
classes=a.classes.split(',')
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('/workspace/scratch/h.npy')
ho,va,fit=data.parts(h)
xf=torch.from_numpy(np.ascontiguousarray(x[fit]));xf=xf[torch.randperm(len(xf),generator=torch.Generator().manual_seed(4242))[:int(a.fitfrac*len(xf))]] if a.fitfrac<1 else xf;xv=torch.from_numpy(np.ascontiguousarray(x[va]))
t=time.time();torch.manual_seed(a.seed)
kw=json.loads(a.kw)
net={'set':nets.SetNet,'mp':nets.MPNet}[a.net](len(classes)+1,**kw)
npar=sum(p.numel() for p in net.parameters())
print(a.id,'params',npar,'classes',classes,flush=True)
hist=trainlib.fit(net,xf,xv,classes,a.steps,bs=a.bs,lr=a.lr,wd=a.wd,seed=a.seed,log=lambda s:print(s,flush=True),**json.loads(a.fitkw))
wall=time.time()-t
out=f'/workspace/runs/{a.id}';os.makedirs(out,exist_ok=True)
torch.save({'state':net.state_dict(),'args':vars(a)},f'{out}/net.pt')
t=time.time()
D=suite.load()
LR={k:trainlib.logratios(net,v) for k,v in D.items()}
np.savez(f'{out}/logr.npz',**{k:v.astype(np.float32) for k,v in LR.items()})
import analyse
rec=analyse.summary(LR,classes)
rec={'suite':'v7-fresh' if a.fresh else 'v7','time':time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime()),'id':a.id,'family':a.family,'method':a.net,'seed':a.seed,'args':vars(a),'note':a.note,
     'val_ce':hist[-1][2],'train_ce':hist[-1][1],'stored_numbers':npar,'train_wall_s':round(wall,1),'eval_wall_s':round(time.time()-t,1),'cores':a.threads,**rec}
np.save(f'{out}/Jboot.npy',rec.pop('J_boot'))
suite.record_trial('/workspace/trials.jsonl',rec)
print(json.dumps({k:v for k,v in rec.items() if k!='args'},indent=0))
