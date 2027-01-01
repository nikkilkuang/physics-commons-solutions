"""orders g^2, g^3, g^4 of the twist-field level sigma (operators V=(4,0) of dimension 2+w; the same function of w holds for the dual operator (0,2)), hpt/ktw.py -> data/hpt/kjs/VVVV_s.jsonl.   usage: v4s.py nproc
 then: extract4s.py subtracts the terms contained in the flow equations"""
import os
import sys,json,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import ktw
from multiprocessing import Pool
W=(-.05,.03,.05,.08,.12,.18,.25,.35,.45,.55,.65,.75,.85,.92,.97,1.08,1.15,1.3,1.4,1.55,1.7)
def f(w):
    t=time.time(); x=(2+w)/16; r=dict(w=w)
    for o,d in (('VV',(1.,)),('VVV',(1.,.55)),('VVVV',(1.,1.,1.))): v,p=ktw.coef(x,o,d); r[o]=v['row'].real; r['pole_'+o]=float('%.0e'%p['row'].max())
    r['sec']=round(time.time()-t); return r
if __name__=='__main__':
    with Pool(int(sys.argv[1])) as P, open(os.path.dirname(os.path.abspath(__file__))+'/../../data/hpt/kjs/VVVV_s.jsonl','w') as o:
        for r in P.imap(f,W): o.write(json.dumps(r)+'\n'); o.flush(); print(r,flush=True)
