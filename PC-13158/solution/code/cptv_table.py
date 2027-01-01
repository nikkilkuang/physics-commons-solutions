"""tables of S_j(x) for the scalar perturbations; usage: cptv_table.py kind i n  -> data/cptv_{kind}_{i}.json (part i of n);   cptv_table.py merge n  joins the parts -> data/cptv_{kind}.json"""
import os
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cptv import *
import json
if sys.argv[1]=='merge':
    for kind in 'em': json.dump(sorted((r for i in range(int(sys.argv[2])) for r in json.load(open(os.path.dirname(os.path.abspath(__file__))+f'/../data/cptv_{kind}_{i}.json'))),key=lambda r:r['D']),open(os.path.dirname(os.path.abspath(__file__))+f'/../data/cptv_{kind}.json','w'))
    sys.exit()
kind,i,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
D=[2.02+0.05*k for k in range(20)]+[3.03+0.08*k for k in range(12)]; D=[d for d in D if abs(d-3)>0.02 and abs(d-4)>0.02]
out=[]
for d in D[i::n]:
    x=(d/16 if kind=='e' else 1/d); s=Svec(mp.mpf(x)+mp.mpf('1e-7'),kind); out.append(dict(x=float(x)+1e-7,D=d,**{k:float(s[k]-s['0']) for k in ('s','p','t','pl')},S0=float(s['0'])))
json.dump(out,open(os.path.dirname(os.path.abspath(__file__))+f'/../data/cptv_{kind}_{i}.json','w'))
