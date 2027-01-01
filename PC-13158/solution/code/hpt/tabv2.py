"""second-order energies E_j(VV) on a fine grid of w (levels 0,p,t,pl,h)"""
import os
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import kjs,json,numpy as np
kjs.PAR.update(nc=30,ns=10,nr=16,h=.24,h1=.17); W=[float(l) for l in open(0)] if len(sys.argv)>1 else sorted(set([round(-.07+.04*i+.001,3) for i in range(50)]+[json.loads(l)['w'] for l in open(os.path.dirname(os.path.abspath(__file__))+'/../../data/hpt/kjs/VVVV.jsonl')])); out=[]
for w in W:
    if min(abs(w),abs(w-1),abs(w-2))<.004: continue
    out.append(dict(w=w,**{l:kjs.coef((2+w)/16,l,'VV')[0]['row'].real for l in ('0','p','t','pl','h')}))
json.dump(out,open(os.path.dirname(os.path.abspath(__file__))+'/../../data/hpt/kjs/VV.json','w'),indent=0); print(len(out),out[0],out[-1])
