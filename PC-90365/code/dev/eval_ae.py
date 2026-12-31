"""Candidates of family A: the package's autoencoders, retrained on FIT only (VA for early stopping), evaluated on J."""
import sys,time,json,os,types;sys.path.insert(0,'/workspace/code');sys.path.insert(0,'/task/reference')
import numpy as np, torch
import train as T, suite, data
torch.set_num_threads(4)
x=np.load('/data/public/train_background.npy',mmap_mode='r');h=np.load('/workspace/scratch/h.npy')
ho,va,fit=data.parts(h)
D=suite.load()
fi=np.where(fit)[0];rng=np.random.default_rng(1000)
xva=np.ascontiguousarray(x[va])[:200000]
z0=None
os.makedirs('/workspace/runs/ae',exist_ok=True)
def run(name,seed,n):
    t=time.time()
    i=np.sort(np.random.default_rng(seed).permutation(fi)[:n]);xtr=np.ascontiguousarray(x[i])
    z=np.log1p(np.clip(xtr[:500_000],0,None));z[:,1::3]=xtr[:500_000,1::3];z[:,2::3]=xtr[:500_000,2::3]
    mean,std=z.mean(0),z.std(0)+1e-3
    torch.manual_seed(seed)
    if name=='pilot_ae': m=T.AE([57,32,8],pre=T.Pre(mean,std));a=(8,2048,2e-3)
    elif name=='pilot_ae_wide': m=T.AE([57,48,16,6],pre=T.Pre(mean,std));a=(8,2048,2e-3)
    elif name=='example_ae': m=T.AE([57,16,3],bias_enc=False);a=(10,1024,1e-3)
    elif name=='st': m=T.ST();a=None
    log=[]
    if a: T.train(m,xtr,xva,*a,seed,log.append)
    wall=time.time()-t
    @torch.no_grad()
    def sc(X): return np.concatenate([m(torch.from_numpy(np.asarray(X[j:j+262144]))).numpy() for j in range(0,len(X),262144)]).astype(np.float64)
    s={k:sc(v) for k,v in D.items()}
    r=suite.metrics(s)
    st={k:100*np.exp(suite.lntpr(np.sort(s[k]),suite.thresholds(s['bkg'])[1])) for k in suite.STRESS}
    rec={'suite':'v7','time':time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime()),'id':f'A-{name}-{seed}','family':'A','method':name,'seed':seed,'n_fit':len(xtr) if a else 0,'J_LOGO':r['J'],'J_all':r['J'],'J_sigma':r['J_sigma'],
         'tpr_1e-5_percent':{k:round(v,4) for k,v in r['tpr_1e-5_percent'].items()},'stress_tpr_1e-5_percent':st,'val_loss':log[-1].strip() if log else None,'stored_numbers':T.nparams(m),'train_wall_s':round(wall,1),'cores':16}
    suite.record_trial('/workspace/trials.jsonl',rec);np.save(f'/workspace/runs/ae/{name}_{seed}_Jboot.npy',r['J_boot'])
    print(rec['id'],'J %.3f +- %.3f'%(r['J'],r['J_sigma']),rec['tpr_1e-5_percent'],{k:round(v,3) for k,v in st.items()},rec['val_loss'],flush=True)
for s in (1001,1002,1003): run('pilot_ae',s,1800000)
run('pilot_ae_wide',1001,1800000);run('example_ae',1001,1800000);run('st',0,1800000)
