#!/usr/bin/env python3
"""alpha in form (a) and form (b2) as a function of the largest size used, and its change when this size is added, in units of the standard error of such a change, sqrt(e_old^2 - e_new^2) (data that are added to a fit, same form).
 The smallest size, the window and the priors are those of the main fits -> table lmaxdep, numbers solution/tables/headline_lm.json (d{D}L{Lmax}: a, ea, b, eb, deva, devb; cha, zcha, chb, zchb: change against the next smaller largest size).
 usage: lmaxdep.py [d ...] (without argument 4 5 6)"""
import sys,json,os,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
PT=['i2','i4~.05','cw','c4~.3','iw~.1']; LM={4:(24,(64,96,128,192)),5:(16,(32,48,64)),6:(12,(24,32,48))}; SD=(.005,.01,.015,.02,.03,.04,.05,.07,.1); J='./solution/tables/headline_lm.json'
r=json.load(open(J)) if os.path.exists(J) else {}
print('| d | largest size (m = 1 / m = 0) | form (a): alpha | (alpha - 1/d)/error | change, in its standard error | form (b2): alpha | (alpha - 1/d)/error | change, in its standard error |\n|---|---|---|---|---|---|---|---|')
for D in [int(x) for x in sys.argv[1:]] or [4,5,6]:
    Lm,LX=LM[D]; X=Data(D,['1','0'],[8,12,16,24,32,48,64,96,128,192,256]); old=None
    for Lx in LX:
        R=X.select(kmax=.8,Lmin=Lm,Lmax=Lx); top={m:max(int(q[0][1]) for q in R if q[0][0]==m) for m in ('1','0')}
        if max(top.values())<Lx: continue
        F=Fit(X,R); v=[F.run(PT+t,sds=SD) for t in ([],['i0.5~.3'])]; v=[(float(o['alpha']),float(o['err'])) for o in v]; q=dict(a=v[0][0],ea=v[0][1],b=v[1][0],eb=v[1][1],deva=(v[0][0]-1/D)/v[0][1],devb=(v[1][0]-1/D)/v[1][1]); c=['-','-']
        if old:
            for i,x in enumerate('ab'): s=max(old[i][1]**2-v[i][1]**2,1e-12)**.5; q['ch'+x]=v[i][0]-old[i][0]; q['ech'+x]=s; q['zch'+x]=q['ch'+x]/s; c[i]=f"{q['ch'+x]:+.4f}, {q['zch'+x]:+.1f}"
        old=v; r[f'd{D}L{Lx}']={k:round(x,5) for k,x in q.items()}; r[f'd{D}L{Lx}']['n']=len(R)
        print(f"| {D} | {top['1']} / {top['0']} | {v[0][0]:.4f} +- {v[0][1]:.4f} | {q['deva']:+.1f} | {c[0]} | {v[1][0]:.4f} +- {v[1][1]:.4f} | {q['devb']:+.1f} | {c[1]} |",flush=True)
json.dump(r,open(J,'w'),indent=1)
