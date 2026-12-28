#!/usr/bin/env python3
"""Recoil spread of an evaporating Schwarzschild hole and the radius an anchored surface needs.
Units G=hbar=c=1.  Uses data/fluxes.json (alpha, s, d_E, d_P per field).
dM/dt=-alpha/M^2, hole velocity dv=-dp_rad/M, dx=v dt.
Var x_i(t) = (d_P M0^4/(9 alpha^3)) K(mu),  mu=M/M0,
K(mu)=int_mu^1 z^-3 (z^3-mu^3)^2 dz = (1-mu^4)/4-2mu^3(1-mu)+mu^6(mu^-2-1)/2.
"""
import json, os, numpy as np
from scipy.special import erf
from scipy.optimize import brentq
HERE=os.path.dirname(os.path.abspath(__file__)); DATA=os.path.join(HERE,"..","data")
F=json.load(open(os.path.join(DATA,"fluxes.json")))
K=lambda m:(1-m**4)/4-2*m**3*(1-m)+m**6*(1/m**2-1)/2 if m>0 else 0.25
pin=lambda q:erf(q/np.sqrt(2))-np.sqrt(2/np.pi)*q*np.exp(-q*q/2)   # P(|x|<q sigma), 3 Gaussian components
def summary(fields,mult=None):
    mult=mult or [1]*len(fields)
    t={k:sum(m*F[f][k] for f,m in zip(fields,mult)) for k in("alpha","s_rate","d_E","d_P")}
    a,s,dE,dP=t["alpha"],t["s_rate"],t["d_E"],t["d_P"]; beta=s/(8*np.pi*a)
    mu=np.sqrt(beta/(1+beta)); unit=2*np.sqrt(4*np.pi)       # r_h sqrt(S_BH) = 2 sqrt(4 pi) M0^2
    sig=lambda m:np.sqrt(dP*K(m)/(9*a**3))                    # in M0^2
    r=dict(alpha=a,s_rate=s,d_E=dE,d_P=dP,beta=beta,mu_page=mu,t_page_over_tev=1-mu**3,t_ev_over_M03=1/(3*a),
           S_page_max_over_S0=mu**2, sigma_page_M02=sig(mu),sigma_end_M02=sig(0),
           C_page=sig(mu)/unit,C_end=sig(0)/unit, v_rms1_page=np.sqrt(dP/(2*a)*(1/mu**2-1)))
    q=lambda e:brentq(lambda x:1-pin(x)-e,1e-3,12)
    for e in(0.5,0.1,0.01,0.001): r[f"R_{e}_page"]=q(e)*r["C_page"]; r[f"R_{e}_end"]=q(e)*r["C_end"]
    return r
if __name__=="__main__":
    out={}
    for name,f,m in [("photon+graviton",["photon","graviton"],None),
                     ("photon+graviton+3nu(massless)",["photon","graviton","neutrino(2 states)"],[1,1,3]),
                     ("one scalar",["scalar"],None),("graviton only",["graviton"],None),
                     ("100 scalars",["scalar"],[100])]:
        r=summary(f,m); out[name]=r; print(name); [print("   %-22s %.6g"%kv) for kv in r.items()]
    json.dump(out,open(os.path.join(DATA,"recoil.json"),"w"),indent=1)
