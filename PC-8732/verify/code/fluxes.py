#!/usr/bin/env python3
"""Hawking (Unruh-state) fluxes of Schwarzschild from greybody factors, per field.

Input : data/greybody_s*.npz   (units r_h = 2M = 1, T_H = 1/4pi)
Output: data/fluxes.json       (units G=hbar=c=1, M=1:  dE/dt = alpha/M^2, dS/dt = s/M,
                                 d<E^2>_c/dt = d_E/M^3, d<P_i^2>_c/dt = d_P/M^3 per Cartesian component)

h   = number of helicity states summed over (scalar 1, photon 2, graviton 2, Weyl/Majorana neutrino 2:
      a particle and an antiparticle state, or two helicities)
N_l = Gamma_l/(e^{8 pi M w} -+ 1).   Upper sign bosons.
Energy-variance and entropy fluxes are those of independent Gaussian (thermal, attenuated) modes.
Momentum-variance flux: P_i couples modes l,l and l,l+1 at the same helicity; for Gaussian states with
occupation numbers N_l,  <P_z^2>_c rate = (h/2pi) int dw w^2 sum_{l,l'} C_{ll'} N_l (1 +- N_l'),
with C the summed squared matrix elements of n_z between spin-weighted harmonics.
"""
import numpy as np, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); DATA=os.path.join(HERE,"..","data")

def xlogx(x):
    x=np.asarray(x,float); out=np.zeros_like(x); m=x>0; out[m]=x[m]*np.log(x[m]); return out

def fluxes(s,h,tag="",verbose=False,drop=None):
    d=np.load(os.path.join(DATA,f"greybody_s{s:g}{tag}.npz")); w,wt,G,ls=d["w"],d["wt"],d["G"],d["ls"]
    if drop: G,ls=G[:-drop],ls[:-drop]
    ferm=(s==0.5); eta=-1.0 if ferm else 1.0
    bz=1/(np.exp(4*np.pi*w)+1) if ferm else 1/np.expm1(4*np.pi*w)
    N=G*bz; deg=(2*ls+1)[:,None]
    I=lambda f:(h/(2*np.pi))*np.sum(wt*f)
    number=I((deg*N).sum(0)); E=I(w*(deg*N).sum(0)); DE=I(w**2*(deg*N*(1+eta*N)).sum(0))
    S=I((deg*(eta*xlogx(1+eta*N)-xlogx(N))).sum(0))
    # momentum variance
    diag=np.zeros_like(w); off=np.zeros_like(w); poiss=np.zeros_like(w)
    for i,l in enumerate(ls):
        if s>0: diag+=s*s*(2*l+1)/(3*l*(l+1))*N[i]*(1+eta*N[i])
        if i+1<len(ls): off+=((l+1)**2-s*s)/(3*(l+1))*(N[i]*(1+eta*N[i+1])+N[i+1]*(1+eta*N[i]))
        poiss+=(2*l+1)/3*N[i]
    DP=I(w**2*(diag+off)); DPp=I(w**2*poiss)
    # convert from r_h=1 to M=1:  w[1/r_h]=w/(2M)
    out=dict(s=s,h=h,number=number/2,alpha=E/4,s_rate=S/2,d_E=DE/8,d_P=DP/8,d_P_poisson=DPp/8,maxerr=float(d["E"].max()))
    if verbose:
        frac=[float(I(w*(deg*N)[i])/E) for i in range(len(ls))]; print(f"   s={s:g} energy fraction by l:",["%.2e"%x for x in frac])
    return out

FIELDS={"scalar":(0,1),"neutrino(2 states)":(0.5,2),"photon":(1,2),"graviton":(2,2)}

if __name__=="__main__":
    tag=sys.argv[1] if len(sys.argv)>1 else ""
    res={}
    for name,(s,h) in FIELDS.items():
        r=fluxes(s,h,tag,verbose=True); res[name]=r
        print(f"{name:20s} N={r['number']:.6e} alpha={r['alpha']:.6e} dS/dt*M={r['s_rate']:.6e} beta={r['s_rate']/(8*np.pi*r['alpha']):.5f} d_E={r['d_E']:.6e} d_P={r['d_P']:.6e} (Poisson {r['d_P_poisson']:.6e}) d_P/alpha={r['d_P']/r['alpha']:.5f}")
    json.dump(res,open(os.path.join(DATA,f"fluxes{tag}.json"),"w"),indent=1)
