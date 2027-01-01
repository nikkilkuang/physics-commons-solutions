"""table of second-, third- and fourth-order energies for the scalar perturbation V=(4,0) with coupling g; levels 0,p,t,pl,h (h=(1/(4q),-1/(4q)) is the dual of the polarization, needed for the KT side)"""
import os
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import kjs,json,numpy as np
kjs.PAR.update(nc=22,ns=8,nr=13,h=.24,h1=.17); P=os.path.dirname(os.path.abspath(__file__))+'/../../data/hpt/kjs/VVVV.jsonl'
for w in map(float,sys.argv[1:]):
    x=(2+w)/16; r=dict(w=w,x=x)
    for l in ('0','p','t','pl','h'):
        r[l]={}
        for ops in ('VV','VVV','VVVV'):
            if ops=='VVV' and l!='t': continue
            v,p,_=kjs.coef(x,l,ops); r[l][ops]=v['row'].real; r[l][ops+'_pole']=float(np.max(p['row']))
    open(P,'a').write(json.dumps(r)+'\n')
