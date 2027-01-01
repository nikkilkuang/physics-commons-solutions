"""The five rays registered in Physics Commons PC-5395 (vectors as printed in submission/verify.py of the solution linked in issue #504,
github.com/youn34756-ship-it/PC-005395 at commit aeb4954b036d) and their place in my orbit list.
Coordinates: nonempty subsets of {1..5} by size, then lexicographically.  Output: orbit id and a permutation p with
h_representative(S) = h_registered(p(S)) for all S, checked exactly."""
import json,os
from itertools import combinations,permutations
if not __debug__: raise SystemExit('run Python without -O: the checks use assert')
S=[frozenset(c) for r in range(1,6) for c in combinations(range(1,6),r)]
REG={333:(3,3,2,2,2,5,4,4,5,5,5,4,4,4,4,6,6,6,5,5,6,5,6,6,5,6,6,6,6,6,6),
     419:None,612:None,874:None,1313:None}
import sys,re
if len(sys.argv)>1:                                          # optional: path of that verify.py, read as text only
    t=open(sys.argv[1]).read()
    for n in REG: REG[n]=tuple(map(int,re.search(r'%d:\s*\(([^)]*)\)'%n,t).group(1).replace(' ','').strip(',').split(',')))
    json.dump({str(n):v for n,v in REG.items()},open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pc5395_vectors.json'),'w'))
else: REG={int(n):tuple(v) for n,v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pc5395_vectors.json'))).items()}
cls=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../data/classification.json'))); rep={tuple(e['h']):e for e in cls}
for n,v in REG.items():
    h=dict(zip(S,v)); assert len(v)==31
    for p in permutations(range(1,6)):
        w=tuple(h[frozenset(p[i-1] for i in s)] for s in S)
        if w in rep:
            e=rep[w]; assert e['bbs']==n; print('registered %4d -> orbit %3d, representative label 1..5 = registered label %s, status: %s, by %s'%(n,e['id'],''.join(map(str,p)),e['status'],e['certificate']['name'])); break
    else: raise SystemExit('not found')
