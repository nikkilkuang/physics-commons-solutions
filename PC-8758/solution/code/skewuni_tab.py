#!/usr/bin/env python3
"""table of the universal limits S*_q, K*_q for two models each (see skewuni.py). usage: skewuni_tab.py D:mA:mB:q-list:minblock [...] ; d=4 uses data/red_w (REDDIR4)"""
import sys,os,numpy as np,importlib
sys.path.insert(0,'./src'); import skewq,skewjoint
print('| d | models | q | S*_q | S*_q | difference | K*_q | K*_q | difference |'); print('|---|---|---|---|---|---|---|---|---|')
for a in sys.argv[1:]:
    D,mA,mB,Q,lb=a.split(':'); D=int(D); qs=[int(x) for x in Q.split(',')]; w=2-2/D; skewq.R='./data/red_w/' if D==4 else './data/red/'; res={}
    for what in 'SK':
        for m in (mA,mB):
            rows,y,C=skewjoint.data(D,[m],qs,float(lb),what); B,V,c2,nf,nm=skewjoint.fit(rows,y,C,f'{w},4~{5 if what=="S" else 10}')
            for i,k in enumerate(nm):
                if k[0]=='*': res[what,m,k[1]]=(B[i],V[i,i]**.5)
    for q in qs:
        if any((x,m,q) not in res for x in 'SK' for m in (mA,mB)): continue
        f=lambda v,n: f'{v[0]:+.{n}f}({v[1]:.{n}f})'; d=lambda x: (res[x,mA,q][0]-res[x,mB,q][0],np.hypot(res[x,mA,q][1],res[x,mB,q][1]))
        if max(d('S')[1],d('K')[1]/10)>.05: continue
        print(f'| {D} | {mA}, {mB} | {q} | {f(res["S",mA,q],4)} | {f(res["S",mB,q],4)} | {f(d("S"),4)} | {f(res["K",mA,q],3)} | {f(res["K",mB,q],3)} | {f(d("K"),3)} |')
