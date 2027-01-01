"""Exponent and modulation period from self-similarity alone (no harmonics, no use of D_H):
 y(x)=ln[rho(K)-b], x=ln K. For a trial period P the differences y(x+jP)-y(x) must be the constant s*j*P. P is chosen where the scatter of the
 differences (all j with overlap, pooled) is smallest; s = pooled least-squares slope. Errors: block bootstrap over start points x (blocks of P/2).
 If counts grow by a factor 3 per period (three branches per bounce) then s*P = ln 3; this is reported as a check, not imposed.
usage: selfsim.py d C1,C2,.. [Kmin] [--irr ..] [--ext]"""
import argparse, numpy as np
from analyze import *
import fit_all
from fit_all import gather, CHI
def pooled(g,yg,P,idx=None):
    dx=g[1]-g[0]; num=den=0.0; S=[]; X=[]
    for j in range(1,9):
        n=int(round(j*P/dx)); m=len(g)-n
        if m*dx<0.4*P: break
        i=np.arange(m) if idx is None else idx[idx<m]; D=yg[i+n]-yg[i]; t=n*dx; S.append(D); X.append(np.full(len(D),t))
    S=np.concatenate(S); X=np.concatenate(X); s=(S*X).sum()/(X*X).sum(); return s,np.sqrt(((S-s*X)**2).mean())
def estimate(k,r,b,P0=2.3,nb=200,seed=0):
    x=np.log(k); y=np.log(r-b); g=np.linspace(x[0],x[-1],1500); yg=np.interp(g,x,y); Ps=np.linspace(0.8*P0,1.25*P0,181); q=[pooled(g,yg,P) for P in Ps]; i=int(np.argmin([v[1] for v in q])); P=Ps[i]; s,sc=q[i]
    rng=np.random.default_rng(seed); dx=g[1]-g[0]; bl=int(0.5*P/dx); out=[]
    for _ in range(nb):
        st=rng.integers(0,len(g),size=int(np.ceil(len(g)/bl))); idx=((st[:,None]+np.arange(bl)[None])%len(g)).ravel(); qq=[pooled(g,yg,p,idx) for p in Ps[max(i-12,0):i+13]]; h=int(np.argmin([v[1] for v in qq])); out.append((qq[h][0],Ps[max(i-12,0)+h]))
    out=np.array(out); return s,out[:,0].std(),P,out[:,1].std(),sc
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('d',type=int); ap.add_argument('C'); ap.add_argument('Kmin',type=float,nargs='?',default=300.); ap.add_argument('--irr',default='A2,E,T1,T2,A1'); ap.add_argument('--ext',action='store_true'); a=ap.parse_args(); d=a.d; fit_all.EXT=a.ext
    print(f"d/R={d}: self-similarity estimate; compare 1+D_H={1+DH[d]:.4f}, ln3/D_H={np.log(3)/DH[d]:.4f}")
    for irr in a.irr.split(','):
        for C in [float(c) for c in a.C.split(',')]:
            k,r,n=gather(d,irr,C,a.Kmin,1.2e7)
            if len(k)<20 or np.log(k[-1]/k[0])<1.5*np.log(3)/DH[d]: continue
            s,e,P,eP,sc=estimate(k,r,CHI[irr]*(d-2)/(4*np.pi),np.log(3)/DH[d]); print(f"  {irr} C={C:.3f} K={k[0]:.3g}..{k[-1]:.3g}: 1+s={1+s:.4f}+-{e:.4f}  period P={P:.3f}+-{eP:.3f} (factor {np.exp(P):.2f})  s*P/ln3={s*P/np.log(3):.4f}  scatter {100*sc:.1f}%",flush=True)
