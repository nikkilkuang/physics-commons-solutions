"""Sector exponents. Data: densities rho_a(K;C)=dN_a/dK from the complete lists (log-spaced bins) and from the runs of windows.
Models (natural log of rho, unweighted least squares, one sector at a time):
  M0: rho = c K^s                                      (no correction)
  M1: rho = c K^s + b_a,      b_a=chi_a(sigma_d) l0/(4 pi) fixed (sector correction, no free parameter)
  M2: M1 with c -> c [1 + A cos(2 pi ln K/P) + B sin(2 pi ln K/P)],  P=ln3/D_H (log-periodic modulation)
Usage: fit_all.py d C1,C2,.. Kmin1,Kmin2,.. [Kmax]"""
import sys, glob, numpy as np
from scipy.optimize import least_squares
from analyze import *
CHI={'A1':1,'A2':-1,'E':0,'T1':-1,'T2':1}; DIMS={'A1':1,'A2':1,'E':2,'T1':3,'T2':3}
EXT=False          # True: use also the extension files d{d}_{irr}_ext_*.npz (larger K, not part of the common table) and, if Kmax > 1.3e7, d{d}_{irr}_far_*.npz (one more decade, A2 at d/R = 8 and 10)
def gather(d,irr,C,Kmin,Kmax,per_dec=24,keep0=False):
    """grid points K, densities and counts of one sector (complete list and windows); empty bins are left out unless keep0 (needed for sums over sectors)"""
    k=[];r=[];n=[]
    full=sorted(glob.glob(DATA+f'd{d:g}_{irr}_full_*.npz'),key=lambda f:-float(load(f)['runs'][0,1])); kf=0
    if full:
        q=load(full[0]); lo,hi=q['runs'][0]; x=np.sort(q['z'].real[q['z'].imag>-C]); kf=hi; m=int(np.floor(per_dec*np.log10(hi/Kmin)))
        if m>=1:
            e=hi*10.0**(-np.arange(m,-1,-1)/per_dec); c=np.diff(np.searchsorted(x,e)); k+=list(np.sqrt(e[1:]*e[:-1])); r+=list(c/np.diff(e)); n+=list(c)
    for f in sorted(glob.glob(DATA+f'd{d:g}_{irr}_log_*.npz')+(glob.glob(DATA+f'd{d:g}_{irr}_ext_*.npz') if EXT else [])+(glob.glob(DATA+f'd{d:g}_{irr}_far_*.npz') if EXT and Kmax>1.3e7 else [])):
        q=load(f); 
        if len(q['bad']): print("warning: failed windows in",f,len(q['bad']))
        kk,rr,nn=density(q,C); ok=(kk>max(kf,Kmin))&(kk<Kmax); k+=list(kk[ok]); r+=list(rr[ok]); n+=list(nn[ok])
    k=np.array(k); r=np.array(r); n=np.array(n); o=np.argsort(k); k,r,n=k[o],r[o],n[o]; ok=(k<Kmax)&((n>0)|keep0); return k[ok],r[ok],n[ok]
def model(p,k,b,mod,P,k0):
    c=np.exp(p[0]+p[1]*np.log(k/k0)); 
    if mod: c=c*(1+p[2]*np.cos(2*np.pi*np.log(k)/P)+p[3]*np.sin(2*np.pi*np.log(k)/P))
    return c+b
def fit_model(k,r,which,d,irr):
    b=0.0 if which=='M0' else CHI[irr]*(d-2)/(4*np.pi); P=np.log(3)/DH[d]; k0=np.exp(np.log(k).mean()); mod=which=='M2'
    f=lambda p:np.log(np.maximum(model(p,k,b,mod,P,k0),1e-9))-np.log(r); p0=[np.log(np.median(r)),0.47]+([0,0] if mod else [])
    s=least_squares(f,p0,x_scale=[1,.1]+([.1,.1] if mod else [])); dof=max(len(k)-len(p0),1); cov=np.linalg.inv(s.jac.T@s.jac)*(s.fun@s.fun)/dof
    return s.x[1],np.sqrt(cov[1,1]),np.sqrt((s.fun@s.fun)/len(k)),(np.hypot(*s.x[2:4]) if mod else 0),np.exp(s.x[0])*k0**(-s.x[1])
if __name__=='__main__':
    d=int(sys.argv[1]); Cs=[float(x) for x in sys.argv[2].split(',')]; Km=[float(x) for x in sys.argv[3].split(',')]; Kx=float(sys.argv[4]) if len(sys.argv)>4 else 1e12
    print(f"d/R={d}: 1+D_H={1+DH[d]:.4f};  paper's value 1+d_H/2={1+DH[d]/2:.3f}.  exponent of N(K) = 1+s;  columns: M0 | M1 | M2 (modulation amplitude)")
    for C in Cs:
        for km in Km:
            print(f" C={C:.3f} (2C/g0={2*C/G0[d]:.2f}) K>={km:g}")
            for irr in ('A1','A2','E','T1','T2'):
                k,r,n=gather(d,irr,C,km,Kx)
                if len(k)<6: continue
                o=[fit_model(k,r,w,d,irr) for w in ('M0','M1','M2')]
                print(f"   {irr:2s} {len(k):3d} pts K={k[0]:.3g}..{k[-1]:.3g} zeros={n.sum():7d}: "+' | '.join(f"1+s={1+x[0]:.4f}+-{x[1]:.4f} rms {x[2]*100:.1f}%" for x in o)+f" (A={o[2][3]:.3f})")
