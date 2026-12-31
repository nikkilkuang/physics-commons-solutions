"""held-out categories: generators v5 / v6 from the stored ratios, class- and group-equal weights, exponent 0.5"""
import sys,os,json;sys.path.insert(0,'/workspace/code');sys.path.insert(0,'/workspace/scratch')
import numpy as np,cmp2
src=open('/workspace/final/collect.py').read();a=src.index('def eff(');b=src.index('for c, h in R[');exec(src[a:b])
N={r['category']:r['n_category_heldout'] for r in map(json.loads,open('/workspace/trials.jsonl')) if r.get('status')=='validation'}
for c in ('EMU','3L','6J','COLL','Z','ZALL','HMET','HLEP','HHT'):
    for g in ('5','6'):
        p=f'/workspace/runs/loco/LOCO{g}-{c}.npz'
        if not os.path.exists(p): continue
        z=np.load(p);o=[]
        for m in ('class','group'):
            w=cmp2.weights('A1,A2,A3,O2,O3,S,K,V'.split(','),list(range(8)),m);e=eff(cmp2.lse(z['lb'].astype(float),w,.5),cmp2.lse(z['lc'].astype(float),w,.5),2017541-N[c]);o.append(m+' '+' / '.join('%.3g±%.2g'%e[f] for f in ('1e-05','1e-04','1e-03')))
        v=eff(z['lb'][:,7].astype(float),z['lc'][:,7].astype(float),2017541-N[c]);print(f'{c} v{g}: '+' | '.join(o)+' | V only (approx.) '+' / '.join('%.3g'%v[f][0] for f in ('1e-05','1e-04')))
