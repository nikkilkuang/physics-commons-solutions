#!/usr/bin/env python3
"""effective exponents without fit: alpha_eff(n; L1, L2) = ln[P_n(L2)/P_n(L1)]/(2 ln(L2/L1)), averaged over modes in bins of k_mid = 2 pi |n|/sqrt(L1 L2) after removing nothing; and the difference between two models.
 usage: locslope.py D models ratio(2|1.5) kmax"""
import sys,numpy as np; sys.path.insert(0,'./src'); from gls import Data
D=int(sys.argv[1]); ms=sys.argv[2].split(','); rt=float(sys.argv[3]); km=float(sys.argv[4]); ALL=[8,12,16,24,32,48,64,96,128,192]; X=Data(D,ms,ALL); bins=[0,.12,.17,.24,.34,.48,.68,.96,1.4]
res={}
for m in ms:
    for L1 in ALL:
        L2=int(L1*rt)
        if (m,L1) not in X.sets or (m,L2) not in X.sets: continue
        ia={i:j for j,i in enumerate(X.idx[(m,L1)])}; ib={i:j for j,i in enumerate(X.idx[(m,L2)])}
        for i in set(ia)&set(ib):
            k=2*np.pi*np.sqrt(X.n2[i]/L1/L2); k2=2*np.pi*np.sqrt(X.n2[i])/L1
            if k2>km: continue
            a=(X.y[(m,L2)][ib[i]]-X.y[(m,L1)][ia[i]])/2/np.log(rt); e=np.hypot(X.e[(m,L2)][ib[i]],X.e[(m,L1)][ia[i]])/2/np.log(rt); res.setdefault(m,[]).append((k,L1,i,a,e,X.K4[i]))
print(f'd={D}: effective alpha from L to {rt:g}L; weighted mean over modes in bins of k (geometric mean); cubic harmonic removed by a linear fit in K4 inside each bin')
print('k bin        '+'  '.join(f'{m:>16s}' for m in ms))
for a,b in zip(bins[:-1],bins[1:]):
    o=[]
    for m in ms:
        r=np.array([t for t in res.get(m,[]) if a<=t[0]<b])
        if len(r)<3: o.append(' '*16); continue
        A=np.array([np.ones(len(r)),r[:,5]]).T; W=1/r[:,4]**2; F=(A*W[:,None]).T@A; c=np.linalg.solve(F,A.T@(W*r[:,3])); e=np.sqrt(np.linalg.inv(F)[0,0]); ch=((r[:,3]-A@c)**2*W).sum(); o.append(f'{c[0]:.4f}({e*1e4:3.0f}) {ch/(len(r)-2):4.1f}')
    print(f'{a:.2f}-{b:.2f}   '+'  '.join(f'{x:>16s}' for x in o))
