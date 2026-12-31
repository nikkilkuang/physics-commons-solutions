import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, json, suite
from synth import FAMILIES
rid=sys.argv[1];n=int(sys.argv[2]) if len(sys.argv)>2 else 25
Z=np.load(f'/workspace/runs/{rid}/logr.npz');rec=[json.loads(l) for l in open('/workspace/trials.jsonl') if json.loads(l)['id']==rid][-1]
cl=rec['args']['classes'].split(',') if isinstance(rec['args']['classes'],str) else rec['args']['classes']
w=np.array([rec['weights'][c] for c in cl]);lb=Z['bkg'].astype(float)
s=suite.composite(lb,w);o=np.argsort(-s)[:n]
x=np.load('ho_bkg.npy',mmap_mode='r')
share=np.exp(lb+np.log(w)[None]-s[:,None])
print('budget share by class among top 40:',dict(zip(cl,np.round(share[np.argsort(-s)[:40]].mean(0),3))))
def f(v): return ' '.join(f'({a:.0f},{b:.2f},{c:.2f})' for a,b,c in v if a>0)
for r,k in enumerate(o):
    e=x[k]
    print(f'{r:3d} s={s[k]:.2f} lead class {cl[int(np.argmax(share[k]))]} MET({e[0]:.0f},{e[2]:.2f}) e[{f(e[3:15].reshape(4,3))}] mu[{f(e[15:27].reshape(4,3))}] j[{f(e[27:].reshape(10,3))}]')
