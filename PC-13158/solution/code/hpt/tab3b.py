"""table of the gamma^2 g coefficient E3_j (operators O,O,V=(4,0)) on a grid of x_p; levels p,t (zero for the ground state and the plaquette level by charge neutrality); all charge assignments are summed (kjs.py), result independent of the regulator direction -> data/hpt/kjs/OOV2.json"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import kjs,json,numpy as np
kjs.PAR.update(nc=36,ns=9,nr=15,h=.22,h1=.15); out=[]
for x in list(np.round(np.arange(.1125,.2601,.0025)+1.3e-5,6)):
    r=dict(x=float(x))
    for l in 'pt':
        v,p,_=kjs.coef(float(x),l,'OOV'); v2,p2,_=kjs.coef(float(x),l,'OOV',dirs=(1.,-.35)); r[l]={k:t.real for k,t in v.items()}; r[l+'_pole']=float(max(np.max(t) for t in p.values())); r[l+'_dir']=max(abs(v[k]-v2[k]) for k in v)
    out.append(r)
json.dump(out,open(os.path.dirname(os.path.abspath(__file__))+'/../../data/hpt/kjs/OOV2.json','w'),indent=0)
_old=os.path.dirname(os.path.abspath(__file__))+'/../../data/hpt/kjs/OOV.json'; old={r['x']:r for r in json.load(open(_old))} if os.path.exists(_old) else {}      # the first, wrong table
for r in out[::3]: print('%.4f'%r['x'],{l:{k:round(t,6) for k,t in r[l].items()} for l in 'pt'},'new-old t',{k:round(r['t'][k]-old[r['x']]['t'][k],5) for k in r['t']} if r['x'] in old else '','poles %.0e direction dependence %.0e'%(max(r['p_pole'],r['t_pole']),max(r['p_dir'],r['t_dir'])))
