"""Numerical test of Lemma 5: q>(1/2)sqrt(min_{[R,R_L]} g_phi) y at random points of L (two thirds of them near L1 and near the critical energy).   usage: lemma5_check.py"""
import numpy as np
rng=np.random.default_rng(1); N=60000; D=rng.random(N)**rng.choice([1,2,.3],N); ND=1-2*D+D**2+2*D**3-D**4; RL=(ND/(1+D+D*D))**(1/3); kap=(1-D)/RL; c=1-kap**3
b=lambda R,ph: 1/R+R*R/2-c*h(R,ph)
def h(R,ph): r=kap*R; return (1-r*np.cos(ph)-1/np.sqrt((1+r*np.cos(ph))**2+(r*np.sin(ph))**2))/kap**2
def RhR(R,ph):                                      # R dh/dR in closed form
    r=kap*R; d=np.sqrt((1+r*np.cos(ph))**2+(r*np.sin(ph))**2); return (-r*np.cos(ph)+r*(np.cos(ph)+r)/d**3)/kap**2
def RRh(R,ph,e=1e-4): return (RhR(R*np.exp(e),ph)-RhR(R*np.exp(-e),ph))/(2*e)      # (R d/dR)^2 h
near=np.arange(N)%3>0; GL=2*b(RL,np.pi); G=GL*np.where(near,1+10**(-9*rng.random(N)),1+3*rng.random(N)); ph=np.where(near,np.pi*(1-10**(-4*rng.random(N))),np.pi*rng.random(N)); z=np.where(near,1-.5*10**(-4*rng.random(N)),rng.random(N)); R=RL*z
y2=8*(b(R,ph)-G/2); ok=(y2>0)&(kap>1e-3); q=1/R-R*R+c*RhR(R,ph); mg=np.full(N,np.inf)
for t in np.linspace(0,1,400): S=R+(RL-R)*t; mg=np.minimum(mg,1/S+2*S*S-c*RRh(S,ph))
use=ok&(mg>0); ratio=q[use]/(.5*np.sqrt(mg[use]*y2[use])); print("points on L: %d, with m_g>0: %d (near L1: %d); smallest q/(sqrt(m_g) y/2) = %.6f (Lemma 5: >1); violations %d"%(ok.sum(),use.sum(),(use&near).sum(),ratio.min(),(ratio<=1).sum()))
