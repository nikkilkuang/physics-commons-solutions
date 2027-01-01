#!/usr/bin/env python3
"""variations of transfer3.py for one width sc of the change that is common to both models. usage: tr3var.py D sc [with3]   with3: also d=3 as reference and the linear extrapolation from d=2 and 3"""
import sys,re,os,subprocess
from concurrent.futures import ThreadPoolExecutor as TP
D=sys.argv[1]; sc=sys.argv[2]; w3=len(sys.argv)>3; Lm,LM={'3':(24,128),'4':(24,192),'5':(16,64),'6':(12,48)}[D]; L2={'3':32,'4':48,'5':32,'6':24}[D]; r2='2:32:0.3869:0.0004'; r3='3:24:0.3135:0.0015'
V=[('**changes k and k^2**',f'1,0 {Lm} {LM} 1 {r2}'),('changes k^0.5 and k^2',f'1,0 {Lm} {LM} 0.5 {r2}'),('k <= 0.6',f'1,0 {Lm} {LM} 1 {r2} 0.6'),('k <= 1.0',f'1,0 {Lm} {LM} 1 {r2} 1.0'),(f'L >= {L2}',f'1,0 {L2} {LM} 1 {r2}'),('reference d = 2 with L >= 64 only',f'1,0 {Lm} {LM} 1 2:64:0.3869:0.0004'),('alpha(2) = 0.3889(3) (from growth exponents)',f'1,0 {Lm} {LM} 1 2:32:0.3889:0.0003'),('three models, m = 0, 1, 3',f'1,0,3 {Lm} {LM} 1 {r2}'),('m = 0 alone',f'0 {Lm} {LM} 1 {r2}'),('m = 1 alone',f'1 {Lm} {LM} 1 {r2}')]
if w3: V+=[('correction from d = 3, alpha(3) = 0.3135(15)',f'1,0 {Lm} {LM} 1 {r3}'),('correction from d = 3, alpha(3) = 0.312(2)',f'1,0 {Lm} {LM} 1 3:24:0.312:0.002'),('linear extrapolation from d = 2 and 3',f'1,0 {Lm} {LM} 1 {r2} {r3}')]
def run(v):
    o=subprocess.run(f'python3 ./src/transfer3.py {D} {v[1]}',shell=True,capture_output=True,text=True,env=dict(os.environ,OMP_NUM_THREADS='1',SC=sc)).stdout.strip().split('\n')[-1]; c=[x.strip() for x in o.split('|')[1:-1]]
    return f'| {v[0]} | {c[1]} | {c[2]} | {c[3]} | {c[4]} | {c[6]} |' if len(c)>6 else f'| {v[0]} | failed: {o[-80:]!r} |'
print(f'| d = {D}, width of the common change {sc}: variation | alpha({D}) | 95 % limit | published value higher by | width of the change of the half difference | chi^2/ndf |\n|---|---|---|---|---|---|')
with TP(3) as p:
    for r in p.map(run,V): print(r,flush=True)
