"""Sensitivity of the fixed rule (final_exponents.py) to the binning of the complete lists (12, 24, 48 bins per decade below K=1e4) and to statistical weights
(least squares weighted with the number of zeros, limited to a factor 3 around the median, instead of equal weights). usage: binning.py d [--irr A2,E,T1,T2] [--kmax 1.2e6]"""
import argparse, numpy as np
from scipy.optimize import least_squares
from analyze import *
from fit_all import gather, CHI
from fit_harm import design
from final_exponents import RULE
def fit(k,r,n,J,b,P,weighted):
    x=np.log(k); x0=x.mean(); y=np.log(r); w=np.sqrt(n/np.median(n)).clip(1/3,3) if weighted else np.ones_like(x); H=design(x,J,P)
    f=lambda p:w*(np.log(np.maximum(np.exp(p[0]+p[1]*(x-x0))*(1+H@p[2:])+b,1e-9))-y); return least_squares(f,np.concatenate([[y.mean(),0.47],np.zeros(2*J)])).x[1]
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('d',type=int); ap.add_argument('--irr',default='A2,E,T1,T2'); ap.add_argument('--kmax',type=float,default=1.2e6); a=ap.parse_args(); d=a.d; P=np.log(3)/DH[d]
    print(f"d/R={d}: median (range) of the 18 fits of the rule, K <= {a.kmax:g}\n| sector | bins per decade | equal weights | weights by counts |\n|---|---|---|---|")
    for irr in a.irr.split(','):
        for pd in (12,24,48):
            o=[]
            for wt in (False,True): v=[fit(*gather(d,irr,C,km,a.kmax,per_dec=pd),J,CHI[irr]*(d-2)/(4*np.pi),P,wt) for C in RULE[d] for km in (300,1000,3000) for J in (2,3)]; o.append(f"{1+np.median(v):.4f} ({1+min(v):.4f}-{1+max(v):.4f})")
            print(f"| {irr} | {pd} | {o[0]} | {o[1]} |",flush=True)
