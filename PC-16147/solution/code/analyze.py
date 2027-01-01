"""exponents from resonance lists.
 full list  : N(K;C), local slope over factors of Lambda, power-law fits
 log windows: density rho(K;C)=#/length in runs centred at K, fit ln rho = a + D ln K (+ log-periodic term)"""
import os, sys, numpy as np
DATA=os.environ.get('LISTS') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data','')          # folder of the lists (LISTS=... overrides it)
from scipy.optimize import least_squares
G0={6:0.849742,8:0.682295,10:0.576185}; DH={6:0.472555,8:0.413969,10:0.378757}
def lam(d): return d-1+np.sqrt((d-1)**2-1)
def load(f): 
    q=np.load(f); return {k:q[k] for k in q.files}
def density(q,C):
    """centre, density and count for every run"""
    z,run,R=q['z'],q['run'],q['runs']; ok=z.imag>-C; n=np.bincount(run[ok],minlength=len(R)); k=(R[:,0]+R[:,1])/2; return k,n/(R[:,1]-R[:,0]),n
def fit(k,rho,per=None,w=None):
    """ln rho = a + s ln k [+ b cos + c sin (2 pi ln k/per)] ; returns slope, its standard error, rms residual"""
    x=np.log(k); y=np.log(rho); X=[np.ones_like(x),x-x.mean()]
    if per: X+= [np.cos(2*np.pi*x/per),np.sin(2*np.pi*x/per)]
    X=np.stack(X,1); W=np.ones_like(x) if w is None else np.sqrt(w); c,*_=np.linalg.lstsq(X*W[:,None],y*W,rcond=None); r=(y-X@c)*W; dof=max(len(x)-X.shape[1],1); cov=np.linalg.inv((X*W[:,None]).T@(X*W[:,None]))*(r@r)/dof
    return c[1],np.sqrt(cov[1,1]),np.sqrt((r@r)/len(x)),c
