"""Differences between sector exponents. The log-periodic modulation is common to all sectors and cancels in the ratios
    R_a(K) = [rho_a(K) - b_a]/dim_a  /  reference(K),   b_a = chi_a(sigma_d) l0/(4 pi)  (no free parameter),
 reference = mean of [rho_b - b_b]/dim_b over the other sectors b != a available at the same K (weights dim_b^2, as in the total count).
 ln R_a = const + (s_a - s_ref) ln K ; error from the scatter (block bootstrap, blocks of half a log-period).
usage: fit_ratio.py d C1,C2 Kmin1,Kmin2 [Kmax] [--irr A1,A2,..] [--ext]  (--ext: include the extension lists)"""
import sys, argparse, numpy as np
from analyze import *
import fit_all
from fit_all import gather, CHI, DIMS
def common(d,irrs,C,Kmin,Kmax):
    G={i:gather(d,i,C,Kmin,Kmax) for i in irrs}; G={i:g for i,g in G.items() if len(g[0])>0}; key=lambda k:np.round(np.log10(k)*24).astype(int)
    ks=set.intersection(*[set(key(g[0])) for g in G.values()]); out={}
    for i,(k,r,n) in G.items():
        q=key(k); sel=[int(np.where(q==x)[0][0]) for x in sorted(ks)]; out[i]=(k[sel],r[sel],n[sel])
    return out
def slope(x,y,nb=1000,bl=12,seed=0):
    X=np.stack([np.ones_like(x),x-x.mean()],1); c=np.linalg.lstsq(X,y,rcond=None)[0]; r=y-X@c; n=len(x); se=np.sqrt(np.linalg.inv(X.T@X)[1,1]*(r@r)/(n-2)); rng=np.random.default_rng(seed); o=[]
    for _ in range(nb):
        st=rng.integers(0,n,size=int(np.ceil(n/bl))); idx=((st[:,None]+np.arange(bl)[None])%n).ravel()[:n]; o.append(np.linalg.lstsq(X,X@c+r[idx]*np.sqrt(n/(n-2)),rcond=None)[0][1])
    return c[1],se,np.std(o),np.exp(c[0]),np.sqrt(r@r/n)
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('d',type=int); ap.add_argument('C'); ap.add_argument('Kmin'); ap.add_argument('Kmax',type=float,nargs='?',default=1e12); ap.add_argument('--irr',default='A1,A2,E,T1,T2'); ap.add_argument('--ext',action='store_true'); a=ap.parse_args(); fit_all.EXT=a.ext; d=a.d; l0=d-2; fl=lambda s:[float(x) for x in s.split(',')]
    print(f"d/R={d}: s_a - s_ref (residual error)[block bootstrap], mean ratio, rms scatter; with and without the sector correction b_a")
    for C in fl(a.C):
        for km in fl(a.Kmin):
            G=common(d,a.irr.split(','),C,km,a.Kmax); irrs=list(G); k=np.exp(np.mean([np.log(G[i][0]) for i in irrs],0)); x=np.log(k); bl=max(2,int(round(0.5*np.log(3)/DH[d]/np.median(np.diff(x)))))
            for corr in (1,0):
                nr={i:(G[i][1]-corr*CHI[i]*l0/(4*np.pi))/DIMS[i] for i in irrs}; o=[]
                for i in irrs:
                    w={j:DIMS[j]**2 for j in irrs if j!=i}; ref=sum(w[j]*nr[j] for j in w)/sum(w.values()); s,se,sb,c,rms=slope(x,np.log(nr[i]/ref),bl=bl); o.append(f"{i} {s:+.4f}({se*1e4:.0f})[{sb*1e4:.0f}] ratio {np.exp(np.mean(np.log(nr[i]/ref))):.4f} rms {rms*100:.1f}%")
                print(f" C={C:.3f} K={k[0]:.3g}..{k[-1]:.3g} {len(k)} pts {'corrected  ' if corr else 'uncorrected'}: "+' | '.join(o),flush=True)
