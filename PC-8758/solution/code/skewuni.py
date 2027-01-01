#!/usr/bin/env python3
"""universality test: limits S*_q (or K*_q) of the block skewness fitted separately for two models, with corrections x^w (free) and x^4 (prior 5), x = q/L; difference of the limits.
 usage: skewuni.py D mA mB q-list minblock [w]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from skewjoint import data,fit
D=int(sys.argv[1]); a,b=sys.argv[2:4]; qs=[int(x) for x in sys.argv[4].split(',')]; lb=float(sys.argv[5]); w=float(sys.argv[6]) if len(sys.argv)>6 else 2-2/D
for what in 'SK':
    r={}
    for m in (a,b):
        rows,y,C=data(D,[m],qs,lb,what); B,V,c2,nf,nm=fit(rows,y,C,f'{w},4~{5 if what=="S" else 10}'); I=[i for i,k in enumerate(nm) if k[0]=='*']; r[m]=(B[I],V[np.ix_(I,I)],c2,nf,[nm[i][1] for i in I])
    q=[x for x in r[a][4] if x in r[b][4]]; ia=[r[a][4].index(x) for x in q]; ib=[r[b][4].index(x) for x in q]; d=r[a][0][ia]-r[b][0][ib]; V=r[a][1][np.ix_(ia,ia)]+r[b][1][np.ix_(ib,ib)]; c2=d@np.linalg.solve(V,d)
    print(f'd={D} {what}*: m={a} minus m={b} (exponent {w:.2f}, blocks >= {lb:g}): '+'  '.join(f'q={x}: {r[a][0][i]:.4f}({1e4*r[a][1][i,i]**.5:.0f}) - {r[b][0][j]:.4f}({1e4*r[b][1][j,j]**.5:.0f}) = {e:+.4f}({1e4*v**.5:.0f})' for x,i,j,e,v in zip(q,ia,ib,d,np.diag(V)))+f'  chi2 of all differences {c2:.1f}/{len(q)}')
