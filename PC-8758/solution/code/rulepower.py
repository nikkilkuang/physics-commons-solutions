#!/usr/bin/env python3
"""power of the decision rule: if the published alpha were exactly right, what would form (b2) return, and how often would the rule 'alpha - 1/d < 2 errors' say 'consistent'? (second look after the fourth review, C3)
 With the data given, alpha = published requires a slow amplitude b (the same in both models): alpha(b) = a0 + s b (tables/headline_bs.json). The estimator of (b2) is linear in the data: its mean is alpha + bias, bias = - sum_j C[alpha,j] b/sigma^2 (prior of width sigma pulls the slow amplitudes j to zero), its scatter in repeated experiments is sqrt((C A'A C)[alpha,alpha]).
 -> solution/tables/headline_pw.json (d4, d5, d6: b, mean, scatter, err, P, Pavg = value averaged over the prior of the slow amplitude). usage: rulepower.py"""
import sys,json,os,numpy as np
from math import erf
sys.path.insert(0,'./src'); from gls import Data,Fit
T='./solution/tables/'; bs=json.load(open(T+'headline_bs.json')); PUB={4:.2537,5:.232,6:.197}; CFG={4:24,5:16,6:12}; PT=['i2','i4~.05','cw','c4~.3','iw~.1','i0.5~.3']; SD=(.005,.01,.015,.02,.03,.04,.05,.07,.1,.14); Ph=lambda x: .5*(1+erf(x/2**.5)); O={}
for D,Lm in CFG.items():
    if f'd{D}' not in bs: continue
    X=Data(D,['1','0'],[8,12,16,24,32,48,64,96,128,192,256]); F=Fit(X,X.select(kmax=.8,Lmin=Lm)); o=F.run(PT,sds=SD); A,nm,pr=F.assemble(PT,o['w']); sd=o['sd']; g=np.concatenate([np.array([1/q**2 if q>0 else 0. for q in pr]),np.zeros(F.no),np.full(F.no,1/sd**2)]); I=A.T@A; C=np.linalg.inv(I+np.diag(g)); j=[i for i,n in enumerate(nm) if n.startswith('i0.5[')]; assert len(j)==2 and abs(np.sqrt(C[0,0])-o['err'])<1e-6
    b=bs[f'd{D}']['need_pub']; bias=-sum(C[0,i]*g[i] for i in j)*b; sc=np.sqrt((C@I@C)[0,0]); m=PUB[D]+bias; e=o['err']; O[f'd{D}']=dict(b=b,mean=round(float(m),4),scatter=round(float(sc),4),err=round(float(e),4),P=round(Ph((1/D+2*e-m)/sc),3),Pavg=round(Ph((1/D+2*e-PUB[D])/e),3)); print(D,O[f'd{D}'],flush=True)
json.dump(O,open(T+'headline_pw.json','w'),indent=1)
