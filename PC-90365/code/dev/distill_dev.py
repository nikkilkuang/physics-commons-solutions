"""distill_dev.py --id X --teacher run1+run2 --kw JSON --fitkw JSON [--logo 1]: student for budget10k, evaluated on the HO suite."""
import sys,time,json,os,argparse;sys.path.insert(0,'/workspace/code')
ap=argparse.ArgumentParser();ap.add_argument('--id',required=True);ap.add_argument('--teacher',required=True);ap.add_argument('--kw',default='{}');ap.add_argument('--fitkw',default='{}')
ap.add_argument('--alpha',type=float,default=0.5);ap.add_argument('--weights',default='group');ap.add_argument('--logo',type=int,default=0);ap.add_argument('--threads',type=int,default=4);ap.add_argument('--seed',type=int,default=1000);ap.add_argument('--note',default='')
a=ap.parse_args()
import numpy as np, torch
torch.set_num_threads(a.threads)
import data, suite, nets, trainlib, distill, export, synth
from store import build
from synth import FAMILIES, GROUPS, STRESS
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('/workspace/scratch/h.npy');ho,va,fit=data.parts(h)
xf=torch.from_numpy(np.ascontiguousarray(x[fit]));xv=torch.from_numpy(np.ascontiguousarray(x[va]))
P=lambda s:print(s,flush=True)
t0=time.time();M=[]
for r in a.teacher.split('+'):
    d=torch.load(f'/workspace/runs/{r}/net.pt');cl=d['args']['classes'].split(',');n=nets.SetNet(len(cl)+1,**json.loads(d['args']['kw']));n.load_state_dict(d['state']);M.append(n.eval())
kw=json.loads(a.kw);fk=json.loads(a.fitkw)
T=trainlib.Trainer(M[0].pre,M[0].keys,xf,xv,cl,log=P)
comb=lambda c:export.PowerMean(len(cl),a.alpha,synth.class_weights(c,a.weights));lb=distill.teacher_logratios(M,T.sb);P(f'teacher log-ratios {time.time()-t0:.0f}s')
D=suite.load();S={k:build(M[0].pre,torch.from_numpy(np.array(v)),keys=M[0].keys) for k,v in D.items()};P(f'suite features {time.time()-t0:.0f}s')
def run(classes,tag):
    torch.manual_seed(a.seed);n=nets.SetNet(1,**kw);h=distill.fit_student(n,T,M,comb(classes),classes,seed=a.seed,lb=lb,log=P,**fk)
    return n,h
def sc(n): return {k:trainlib.store_logits(n,s)[:,0].double().numpy() for k,s in S.items()}
out=f'/workspace/runs/{a.id}';os.makedirs(out,exist_ok=True)
n,hist=run(cl,'all');s=sc(n);wall=time.time()-t0
np.savez(f'{out}/score.npz',**{k:v.astype(np.float32) for k,v in s.items()});torch.save({'state':n.state_dict(),'args':vars(a)},f'{out}/net.pt')
r=suite.metrics(s);t=suite.thresholds(s['bkg'])[1]
export.export(export.Student(n),f'{out}/model.onnx',chunks=1);sys.path.insert(0,'/task');import check
npar=check.inspect_model(f'{out}/model.onnx')[0]['params']
rec={'suite':'v7','time':time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime()),'id':a.id,'family':'D-student','method':'distilled set net','seed':a.seed,'args':vars(a),'note':a.note,'distill_loss':hist[-1][1],'stored_numbers':npar,'train_wall_s':round(wall),'cores':a.threads,
     'J_all':r['J'],'J_sigma':r['J_sigma'],'tpr_1e-5_percent':{k:round(v,4) for k,v in r['tpr_1e-5_percent'].items()},'stress_tpr_1e-5_percent':{k:round(100*float((s[k]>t).mean()),4) for k in STRESS}}
if a.logo:
    pb,sf={},{}
    for g,fs in GROUPS.items():
        m,_=run([c for c in cl if c not in fs],g);b=trainlib.store_logits(m,S['bkg'])[:,0].double().numpy()
        for f in fs: pb[f]=b;sf[f]=trainlib.store_logits(m,S[f])[:,0].double().numpy()
    r2=suite.metrics({'bkg':b,**sf},per_family_bkg=pb);rec['J_LOGO']=r2['J'];rec['J_sigma']=r2['J_sigma'];rec['tpr_logo_1e-5_percent']={k:round(v,4) for k,v in r2['tpr_1e-5_percent'].items()};np.save(f'{out}/Jboot.npy',r2['J_boot'])
suite.record_trial('/workspace/trials.jsonl',rec);P(json.dumps({k:v for k,v in rec.items() if k!='args'},indent=0))
