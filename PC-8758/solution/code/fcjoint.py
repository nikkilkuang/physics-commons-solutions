#!/usr/bin/env python3
"""forecast: error of alpha and of a common slow amplitude b (term k^ws, both pure models) at dimension D when run sets are added or improved. Errors do not depend on the data values (linear model).
 b is free, with prior (b2: .3 per model), or with an external measurement of width sb (skewness). usage: fcjoint.py D ws Lmin kmax sd 'm:L:factor or m:L=fromL:factor,...' [...]"""
import sys,numpy as np; sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ws=float(sys.argv[2]); Lm=int(sys.argv[3]); km=float(sys.argv[4]); sd=float(sys.argv[5]); SZ=[12,16,24,32,48,64,96,128]
for spec in sys.argv[6:] or ['']:
    X=Data(D,['0','1'],SZ)
    for t in [x for x in spec.split(',') if x]:
        m,L,f=t.split(':'); f=float(f); L,_,L0=L.partition('='); L=int(L)
        if L0: q0=(m,int(L0)); X.sets[(m,L)]=X.sets[q0]; X.e[(m,L)]=X.e[q0]*f; X.y[(m,L)]=X.y[q0]+.5*np.log(L/int(L0)); X.idx[(m,L)]=X.idx[q0]
        else: X.e[(m,L)]=X.e[(m,L)]*f
    F=Fit(X,X.select(kmax=km,Lmin=Lm,emax=.06)); T=['i2','i4~.05','cw','c4~.3','iw~.1','q~.3','h~.3']; o=[]
    o.append(('(a)',F.run(T,sds=(sd,))['err']))
    o.append(('(b2)',F.run(T+[f'i{ws}~.3'],sds=(sd,))['err']))
    r=F.run(T+[f'Mi{ws}'],sds=(sd,)); i=r['nm'].index(f'Mi{ws}[all]'); o.append(('b free',r['err'])); o.append(('  its b',r['e'][i]))
    for sb in (.07,.05): r=F.run(T+[f'Mi{ws}~{sb}'],sds=(sd,)); o.append((f'b with +-{sb}',r['err'])); o.append(('  its b',r['e'][i]))
    print(f'  {spec or "present data":110s} '+'  '.join(f'{n} {v:.4f}' for n,v in o),flush=True)
