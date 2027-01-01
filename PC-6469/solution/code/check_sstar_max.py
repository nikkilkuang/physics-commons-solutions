"""Independent value of S*_K at the solutions with the largest S/S*_K: maximise S over all Kerr-AdS5 holes (r,a,b) with E_h+|J1-J1h|+|J2-J2h| <= E (the rest is gas), by differential evolution.
usage: check_sstar_max.py"""
import sys,warnings; warnings.filterwarnings('ignore'); import numpy as np; from tables6 import *; from scipy.optimize import differential_evolution,minimize
pi=np.pi
def hole(r,a,b):
    Xa,Xb=1-a*a,1-b*b; m=(r*r+a*a)*(r*r+b*b)*(1+r*r)/(2*r*r); return pi*m*(2*Xa+2*Xb-Xa*Xb)/(4*Xa**2*Xb**2),pi*a*m/(2*Xa**2*Xb),pi*b*m/(2*Xa*Xb**2),pi**2*(r*r+a*a)*(r*r+b*b)/(2*r*Xa*Xb)
def best(E,J1,J2):
    def f(z):
        r,a,b=np.exp(z[0]),1/(1+np.exp(z[1])),1/(1+np.exp(z[2])); e,j1,j2,s=hole(r,a,b); ex=e+abs(J1-j1)+abs(J2-j2)-E
        return -s if ex<=0 else 1e3*ex/E+1
    o=max((-differential_evolution(f,[(-4,2),(-8,12),(-8,12)],seed=k,popsize=40,maxiter=3000,tol=1e-12,polish=False).fun for k in range(3))); return o
R,_=ring_rows(); T,_=sat_rows(); A=sorted([r for t in R for r in R[t]],key=lambda r:-r['ratio']); pick=[A[0],A[10],max((r for r in A if r['O2']==0),key=lambda r:r['ratio']),max((r for r in A if abs(r['O2']-1)<1e-6),key=lambda r:r['ratio']),max((r for t in T for r in T[t]),key=lambda r:r['ratio'])]
for r in pick:
    E=r['delta']+r['J1']+r['J2']; b=best(E,r['J1'],r['J2']); print('(%.4f,%.4f,%.2f) E %.5g J1 %.5g J2 %.4g S %.5g  S*=%.6g  brute force %.6g  ratio %.4f %.4f'%(r['kap'],r['O1'],r['O2'],E,r['J1'],r['J2'],r['S'],r['Sst'],b,r['ratio'],r['S']/b))
