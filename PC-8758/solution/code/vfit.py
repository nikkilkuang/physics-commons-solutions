#!/usr/bin/env python3
"""fit of the finite-size growth velocity v(L) = v0 + a L^(-2(1-al)) [1 + b L^(-w)], w = 2(1-al) (tilt correction), 2 or free prior; joint fit over models with common al. usage: vfit.py D models [Lmin list]"""
import sys,os,itertools,numpy as np
from scipy.optimize import least_squares
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else [8,12,16]
T={m:np.atleast_2d(np.loadtxt(f'./data/v/d{D}m{m}.txt')) for m in ms}
def fit(ms,Lmin,corr,sb=0,Lmax=1e9):
    S={m:T[m][(T[m][:,0]>=Lmin)&(T[m][:,0]<=Lmax)] for m in ms}; nd=sum(len(s) for s in S.values())
    def model(p,m,i,L):
        al=p[0]; v0,a=p[1+2*i],p[2+2*i]*0.1; x=2*(1-al); y=a*L**(-x)
        if corr: b=p[1+2*len(ms)+i]; w=x if corr=='w' else float(corr); y=y*(1+b*L**(-w))
        return v0+y
    def res(p):
        r=np.concatenate([(model(p,m,i,S[m][:,0])-S[m][:,1])/S[m][:,2] for i,m in enumerate(ms)])
        if corr and sb: r=np.concatenate([r,p[1+2*len(ms):]/sb])
        return r
    p0=[1/D]+[z for m in ms for z in (T[m][-1,1],1.0)]+([0.0]*len(ms) if corr else [])
    s=least_squares(res,p0,x_scale='jac',xtol=1e-14,ftol=1e-14,gtol=1e-14); C=np.linalg.pinv(s.jac.T@s.jac); e=np.sqrt(np.diag(C)); k=len(p0)-(len(ms) if corr and sb else 0); return s.x,e,2*s.cost,nd-k
if __name__=='__main__':
    for mm in [ms]+[[m] for m in ms]:
        for Lmin in Lm:
            for corr,sb in ((None,0),('w',0),('2',0),('w',5.),('2',10.)):
                try: p,e,c,nd=fit(mm,Lmin,corr,sb)
                except Exception as ex: continue
                if nd<0: continue
                print(f'd={D} models {mm} L>={Lmin} corr={corr} prior={sb}: alpha={p[0]:.4f}({e[0]:.4f}) chi2/ndf={c:.1f}/{nd} v0='+','.join(f'{p[1+2*i]:.6f}' for i in range(len(mm)))+' a='+','.join(f'{p[2+2*i]*.1:.4f}' for i in range(len(mm)))+(' b='+','.join(f'{p[1+2*len(mm)+i]:.2f}({e[1+2*len(mm)+i]:.2f})' for i in range(len(mm))) if corr else ''))
