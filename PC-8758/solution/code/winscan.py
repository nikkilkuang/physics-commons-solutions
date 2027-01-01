#!/usr/bin/env python3
"""slow amplitude from the powers alone in different windows: forms (a), (a) with free k^w amplitude, (b2), and form (a) plus one free slow term b k^q common to all models. Markdown table.
 usage: winscan.py D models Lmin k1,k2,... [q=0.5]"""
import sys; sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=int(sys.argv[3]); ks=[float(v) for v in sys.argv[4].split(',')]; q=sys.argv[5] if len(sys.argv)>5 else '0.5'
X=Data(D,ms,[8,12,16,24,32,48,64,96,128,192,256]); a=['i2','i4~.05','cw','c4~.3','iw~.1']; SD=(.005,.01,.015,.02,.03,.04,.05,.07,.1,.14); c=lambda o: f"{o['alpha']:.4f}({o['err']*1e4:.0f})"
print(f'| window | form (a); chi^2/ndf | (a) with free k^(2 - 2 alpha) amplitude | form (b2) | (a) + b k^{q}, one free b for both models: alpha; chi^2/ndf | b | b in units of its error |\n|---|---|---|---|---|---|---|')
for k in ks:
    F=Fit(X,X.select(kmax=k,Lmin=Lm)); A,B,C,E=(F.run(T,sds=SD) for T in (a,a[:4]+['iw'],a+[f'i{q}~.3'],a+[f'Mi{q}'])); j=E['nm'].index(f'Mi{q}[all]'); b,e=E['p'][j],E['e'][j]
    print(f"| k <= {k:g} | {c(A)}; {A['c2']:.0f}/{A['nd']} | {c(B)} | {c(C)} | {c(E)}; {E['c2']:.0f}/{E['nd']} | {b:+.2f}({e:.2f}) | {b/e:+.1f} |",flush=True)
