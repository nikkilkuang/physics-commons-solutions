#!/usr/bin/env python3
"""alpha in the forms (a) and (b2) when the errors of the modes with n^2 = 1 (and 2) are enlarged, because at d = 5 parallel runs scatter more in these modes than their block errors allow (src/runscatter.py; idea and first version: reviews/delta4_work/inflate.py). usage: lowerr.py D [D ...]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit,read
PT=['i2','i4~.05','cw','c4~.3','iw~.1']; SD=(.005,.01,.015,.02,.03,.04,.05,.07,.1,.14) # as in src/headline.py
print('| d | errors | (a) | chi^2/ndf | (b2) | chi^2/ndf |\n|---|---|---|---|---|---|')
for D in [int(x) for x in sys.argv[1:]]:
    Lm={4:24,5:16,6:12}[D]; S0={(q,l):r for q in ('1','0') for l in (8,12,16,24,32,48,64,96,128,192,256) for r in [read(D,q,l)] if r is not None}
    for n,g1,g2 in (('as used',1,1),('n^2 = 1 times 1.3',1.3,1),('n^2 = 1 and 2 times 1.3',1.3,1.3),('n^2 = 1 times 1.6',1.6,1)):
        S={}
        for k,(o,B,Wt) in S0.items(): q=np.array([sum(v*v for v in x) for x in o]); mu=(B*Wt[:,None]).sum(0)/Wt.sum(); S[k]=(o,mu+np.where(q==1,g1,np.where(q==2,g2,1.))*(B-mu),Wt)
        X=Data(D,['1','0'],sorted({l for _,l in S}),sets=S); F=Fit(X,X.select(kmax=.8,Lmin=Lm)); a,b=[F.run(PT+e,sds=SD) for e in ([],['i0.5~.3'])]
        print(f"| {D} | {n} | {a['alpha']:.4f}({1e4*a['err']:.0f}) | {a['c2']:.0f}/{a['nd']} | {b['alpha']:.4f}({1e4*b['err']:.0f}) | {b['c2']:.0f}/{b['nd']} |",flush=True)
