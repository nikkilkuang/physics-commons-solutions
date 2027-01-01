"""table of the gamma^2 g coefficient E3_j (operators O,O,V=(4,0)) on a grid of x_p; levels p,t (zero for the ground state and the plaquette level by charge neutrality)"""
import os
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import kjs,json,numpy as np
kjs.PAR.update(nc=32,ns=9,nr=15,h=.22,h1=.15); out=[]
for x in list(np.round(np.arange(.1125,.2601,.0025)+1.3e-5,6)):
    r=dict(x=float(x))
    for l in 'pt':
        v,p,_=kjs.coef(float(x),l,'OOV'); r[l]={k:t.real for k,t in v.items()}; r[l+'_pole']=float(max(np.max(t) for t in p.values()))
    out.append(r)
json.dump(out,open(os.path.dirname(os.path.abspath(__file__))+'/../../data/hpt/kjs/OOV.json','w'),indent=0)
for r in out[::3]: print('%.4f'%r['x'],{l:{k:round(t,6) for k,t in r[l].items()} for l in 'pt'},'%.0e'%max(r['p_pole'],r['t_pole']))
