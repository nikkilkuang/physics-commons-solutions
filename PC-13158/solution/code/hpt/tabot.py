"""second-order cross coefficient of O=(1,0) and T=(3,0) spin-2 descendants, and first-order columnar splitting amplitude u3=u(9x) of T"""
import os
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import kjs,json,numpy as np
kjs.PAR.update(nc=30,ns=9,nr=15,h=.22,h1=.15); out=[]
def u(X): q2=X; q=q2**.5; a=1.5/(q2+1); c2=.5-a*q2; b=2*q2+.5-3*a*q2; c11=q*(1-a); return 2**.5*4**(-X)*(c11*3*q/8+c2*(q*q/4+1/8)-b/12)
t=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/../../data/cpt_table.json')); print('check u:',max(abs(u(r['x'])-r['u']) for r in t))
for x in np.round(np.arange(.1,.4601,.01)+2.3e-5,6):
    r=dict(x=float(x),u3=u(9*float(x)))
    for l in 'pt': v,_,_=kjs.coef(float(x),l,'OT'); r[l]={k:z.real for k,z in v.items()}
    out.append(r)
json.dump(out,open(os.path.dirname(os.path.abspath(__file__))+'/../../data/hpt/kjs/OT.json','w'),indent=0); print([(r['x'],round(r['u3'],4),{k:round(v,3) for k,v in r['t'].items()}) for r in out[::4]])
