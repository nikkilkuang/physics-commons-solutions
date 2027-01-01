"""Orbits of the 1319 tight types under S5 x duality h*(A) = sum_{i in A} h(i) + h(N-A) - h(N); published count for n=5: 672 (arXiv:2410.15502, Table I)."""
import json,os,sys
if not __debug__: raise SystemExit('run Python without -O: the checks use assert')
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'..'))
from verify import SUBSETS,INDEX,orbit
from math import gcd
from functools import reduce
cls=json.load(open(os.path.join(H,'../data/classification.json'))); idx={}
for e in cls:
    if e['bbs'] is not None:
        for v in orbit(e['h']): idx[v]=e['id']
N=frozenset(range(1,6)); par={}
def find(x):
    while par.setdefault(x,x)!=x: x=par[x]
    return x
self_dual=0; mism=[]; dual={}; bbs={e['id']:e['bbs'] for e in cls}
st={e['id']:e['status'] for e in cls}
for e in cls:
    if e['bbs'] is None: continue
    h=dict(zip(SUBSETS,e['h'])); h[frozenset()]=0
    d=[sum(h[frozenset([i])] for i in S)+h[N-S]-h[N] for S in SUBSETS]; g=reduce(gcd,d); assert g>0; d=tuple(x//g for x in d)
    j=idx.get(d); assert j is not None,('dual not in list',e['id']); par[find(e['id'])]=find(j); self_dual+=(j==e['id']); dual[e['bbs']]=bbs[j]
    if st[j]!=st[e['id']]: mism.append((e['id'],j))
print('tight types',len(set(idx.values())),' classes under S5 x duality:',len({find(e['id']) for e in cls if e['bbs'] is not None}),' self-dual types',self_dual,' types whose dual has a different status',len(mism))
print('duals of the nine types that no four-variable inequality excludes:',', '.join('%d <-> %d'%(t,dual[t]) for t in (333,419,612,1313,981)))
assert not mism and all(dual[dual[t]]==t for t in dual) and len({find(e['id']) for e in cls if e['bbs'] is not None})==672
assert {t:dual[t] for t in (333,419,612,1313,981)}=={333:346,419:1000,612:492,1313:973,981:981}; print('the numbers quoted in solution.md are confirmed')
