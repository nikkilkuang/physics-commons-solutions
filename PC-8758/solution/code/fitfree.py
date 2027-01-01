#!/usr/bin/env python3
"""Fit with free correction amplitudes: ln P_n^(m)(L) = 2a ln L + A_m + s_n + b_{m,n} L^-w  (s_n universal, sum over models of A constrained: A_first=0)
 option -share 0: s_{m,n} independent for every model. Errors: block bootstrap. usage: fitfree.py D m1,m2 -Lmin 12 -kmax .8 -w scan|value"""
import sys,argparse,numpy as np
sys.path.insert(0,'./src'); import fitpn
a=argparse.ArgumentParser(); a.add_argument('D',type=int); a.add_argument('m'); a.add_argument('-Lmin',type=int,default=12); a.add_argument('-Lmax',type=int,default=999); a.add_argument('-kmax',type=float,default=0.8); a.add_argument('-n2',type=int,default=99)
a.add_argument('-w',default='scan'); a.add_argument('-share',type=int,default=1); a.add_argument('-nb',type=int,default=40); a.add_argument('-minL',type=int,default=3); x=a.parse_args()
sizes=[8,12,16,20,24,32,40,48,56,64,80,96,128,192,256]; data={}; ms=x.m.split(',')
for m in ms:
    for L,v in fitpn.getdata(x.D,m,sizes).items(): data[(m,L)]=v
def fit(rows,w):
    cnt={}
    for r in rows: cnt.setdefault((r[0],r[2]),set()).add(r[1])
    rows=[r for r in rows if len(cnt[(r[0],r[2])])>=x.minL]; mo=sorted({(r[0],r[2]) for r in rows}); so=sorted({r[2] for r in rows}) if x.share else mo; mm=sorted({r[0] for r in rows})
    n=1+len(so)+(len(mm)-1 if x.share else 0)+len(mo); A=np.zeros((len(rows),n)); y=np.zeros(len(rows)); e=np.zeros(len(rows))
    si={o:i for i,o in enumerate(so)}; bi={o:i for i,o in enumerate(mo)}
    for i,(m,L,o,nn,k4,lp,er) in enumerate(rows):
        A[i,0]=np.log(L); A[i,1+si[o if x.share else (m,o)]]=1; c=1+len(so)
        if x.share:
            if mm.index(m)>0: A[i,c+mm.index(m)-1]=1
            c+=len(mm)-1
        A[i,c+bi[(m,o)]]=float(L/16)**(-w); y[i]=lp; e[i]=er
    p,_,rk,_=np.linalg.lstsq(A/e[:,None],y/e,rcond=1e-12); r=(y-A@p)/e; return p,(r**2).sum(),len(rows)-rk,rows,mo,c
def best(rows,ws):
    b=None
    for w in ws:
        q=fit(rows,w)
        if b is None or q[1]<b[0][1]: b=(q,w)
    return b
ws=np.arange(0.4,4.01,0.1) if x.w=='scan' else [float(x.w)]
rows=fitpn.table(data,x.D,x.Lmin,x.Lmax,x.kmax,None,x.n2); (p,c2,nd,rr,mo,c),w=best(rows,ws); rng=np.random.default_rng(2); bs=[]
for _ in range(x.nb):
    (q,_,_,_,_,_),wb=best(fitpn.table(data,x.D,x.Lmin,x.Lmax,x.kmax,rng,x.n2),ws[::2] if len(ws)>8 else ws); bs.append((q[0]/2,wb))
bs=np.array(bs) if bs else np.zeros((1,2)); print(f'free-b d={x.D} m={x.m} L>={x.Lmin} k<={x.kmax} share={x.share} orbits={len(mo)}: alpha={p[0]/2:.4f} +- {bs[:,0].std():.4f} (boot 2.5-97.5%: {np.percentile(bs[:,0],2.5):.4f},{np.percentile(bs[:,0],97.5):.4f}) w={w:.2f}+-{bs[:,1].std():.2f} chi2/ndf={c2:.1f}/{nd}')
