#!/usr/bin/env python3
"""protocol-type fit with alpha FIXED to a known value (validation in d=2, 3): shows which correction terms the data then need. usage: fixa.py D alpha models kmax Lmin term,term [term,term ..]   (terms as in gls.py; env LS=L-list)"""
import sys,os,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); a0=float(sys.argv[2]); ms=sys.argv[3].split(','); km=float(sys.argv[4]); Lm=int(sys.argv[5]); SZ=[int(v) for v in os.environ.get('LS','8,12,16,24,32,48,64,96,128,192,256').split(',')]
X=Data(D,ms,SZ); R=X.select(kmax=km,Lmin=Lm); w=2-2*a0
for T in sys.argv[6:]:
    terms=T.split(','); F=Fit(X,R); F.y=F.y-2*a0*np.log(F.L/16); F.yw=F.Q@F.y; asm=F.assemble
    def a2(t,ww): A,nm,pr=asm(t,ww); pr=pr.copy(); pr[0]=1e-6; return A,nm,pr
    F.assemble=a2; o=F.run(terms,w=w,sds=(1e-6,.002,.005,.01,.015,.02,.03)); print(f"d={D} alpha={a0} fixed k<={km} L>={Lm} n={o['n']} chi2/ndf={o['c2']:.1f}/{o['nd']+1} sd={o['sd']} REML={o['reml']:.1f}  "+' '.join(f'{n}={v:+.4f}({e:.4f})' for n,v,e in list(zip(o['nm'],o['p'],o['e']))[1:]))
