#!/usr/bin/env python3
"""Ratios of the same Fourier mode in two models: P^(a)_n(L)/P^(b)_n(L) = R (1 + D L^-w). The leading power L^{2 alpha} cancels, so w is measured without alpha.
usage: modratio.py D a b L... ; prints the ratio normalised by the value at the largest L and fits common w for all orbits (own D per orbit, common R)"""
import sys,numpy as np
sys.path.insert(0,'./src'); import fitpn
D=int(sys.argv[1]); a,b=sys.argv[2],sys.argv[3]; Ls=[int(x) for x in sys.argv[4:]]
A=fitpn.getdata(D,a,Ls); B=fitpn.getdata(D,b,Ls)
def me(o,B_,W): m=(B_*W[:,None]).sum(0)/W.sum(); n=len(W); return dict(zip(o,zip(m,np.sqrt(((W[:,None]*(B_-m))**2).sum(0)*n/(n-1))/W.sum())))
R={}
for L in Ls:
    if L in A and L in B:
        x,y=me(*A[L]),me(*B[L]); R[L]={o:(x[o][0]/y[o][0],np.hypot(x[o][1]/x[o][0],y[o][1]/y[o][0])) for o in x if o in y}
orb=sorted(set.intersection(*[set(R[L]) for L in R]),key=lambda o:(sum(i*i for i in o),o))
print('orbit'.ljust(14)+''.join(f'L={L}'.rjust(15) for L in R))
for o in orb: print(str(o).replace(' ','').ljust(14)+''.join(f'{R[L][o][0]:.4f}({R[L][o][0]*R[L][o][1]:.4f})'.rjust(15) for L in R))
def fit(kmax,Lmin,w,use):
    rows=[(L,o,np.log(R[L][o][0]),R[L][o][1]) for L in R for o in orb if L>=Lmin and 2*np.pi*np.sqrt(sum(i*i for i in o))/L<=kmax and o in use]
    ob=sorted({r[1] for r in rows}); X=np.zeros((len(rows),1+len(ob))); y=np.zeros(len(rows)); e=np.zeros(len(rows))
    for i,(L,o,v,s) in enumerate(rows): X[i,0]=1; X[i,1+ob.index(o)]=(L/16)**-w; y[i]=v; e[i]=s
    p,_,_,_=np.linalg.lstsq(X/e[:,None],y/e,rcond=1e-12); r=(y-X@p)/e; return (r**2).sum(),len(rows)-1-len(ob),p[0]
for kmax,Lmin in ((0.8,8),(1.0,8),(1.2,12),(1.0,12),(1.6,16)):
    ws=np.arange(0.2,5.01,0.05); c=np.array([fit(kmax,Lmin,w,orb)[0] for w in ws]); i=c.argmin(); nd=fit(kmax,Lmin,ws[i],orb)[1]; ok=ws[c<=c[i]+max(1,c[i]/max(nd,1))]
    print(f'{a}/{b} kmax={kmax} L>={Lmin}: w={ws[i]:.2f} [{ok.min():.2f},{ok.max():.2f}] chi2/ndf={c[i]:.1f}/{nd} R_inf={np.exp(fit(kmax,Lmin,ws[i],orb)[2]):.4f}')
