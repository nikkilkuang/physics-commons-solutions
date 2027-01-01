#!/usr/bin/env python3
"""forms of the isotropic correction: deviation from the known alpha(2) when the d=2 data are weighted like the data of dimension D, next to the difference from the protocol fit in the real data of dimension D (tables/d{D}_forms.txt).
 usage: errlike_tab.py D Lmin Lmax   (sizes at d=2; Lmin and Lmax as in the fits at d=D)"""
import os,subprocess,sys,re
D,La,Lb=sys.argv[1:4]
o=subprocess.run([sys.executable,'./src/errlike.py','1,0',D,La,Lb],capture_output=True,text=True).stdout.split('\n')
r=open(f'./solution/tables/d{D}_forms.txt').read().split('\n')
def rows(l):
    out={}
    for x in l:
        c=[v.strip() for v in x.split('|')[1:-1]]
        if len(c)>4 and re.match(r'[0-9.]+\(',c[1]): out[re.sub(r'q free: q=.*','q free',re.sub(r', \+ k\^4 \(\.05\): q=.*',', + k^4 (.05)',c[0]))]=c
    return out
A,B=rows(o),rows(r); g=lambda c: tuple(float(v) for v in re.match(r'([0-9.]+)\(([0-9.]+)\)',c[1]).groups()); p=list(B)[0]; a0=g(B[p])[0]; a2=0.3869
am=lambda c,t,m: (re.search(re.escape(t)+r'\['+m+r'\]=([+-][0-9.]+\([0-9.]+\))',c[4] if len(c)==5 else c[5] if len(c)>5 else '') or [None,'-'])[1]
print(f'd=2: {o[0]}; d={D}: {r[0]}'); print(f'| isotropic part | d = 2 with the errors of d = {D}: alpha - 0.3869 | chi^2/ndf | d = {D}: alpha - alpha(protocol) | chi^2/ndf | alpha({D}) minus the deviation at d = 2 |\n|---|---|---|---|---|---|')
for k in A:
    if k in B: x,y=g(A[k]),g(B[k]); print(f'| {k} | {x[0]-a2:+.4f}({x[1]:.4f}) | {A[k][2].split(" (")[0]} | '+('0' if k==p else f'{y[0]-a0:+.4f}')+f' ({y[1]:.4f}) | {B[k][2].split(" (")[0]} | {y[0]-x[0]+a2:.4f} |')
print(f'\n| form | term | m = 0: d = 2 with the errors of d = {D} | m = 0: d = {D} | m = 1: d = 2 | m = 1: d = {D} |\n|---|---|---|---|---|---|')
for k,t in ((p,'i2'),(p,'iw'),('k^2 only','i2'),('k^w only, w=2-2alpha','iw'),('k^1.07 only (published omega)','i1.07')):
    if k in A and k in B: print(f'| {k} | {dict(i2="k^2",iw="k^(2 - 2 alpha)").get(t,"k^1.07")} | '+' | '.join(am(q[k],t,m) for m in '01' for q in (A,B))+' |')
