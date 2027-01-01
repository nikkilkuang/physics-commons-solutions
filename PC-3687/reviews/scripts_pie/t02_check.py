"""Lemma 1(a),(b), (3.3), (3.4), (4.1), (4.4) against the definition; rho_sigma by quadrature."""
import sys; sys.path.insert(0,'reviews/scripts_pie')
from lib_pie import *
import mpmath as mp, random
ctx.prec=700; mp.mp.dps=40
def toc(x):
    return mp.mpc(mp.mpf(x.real.mid().str(60,radius=False)),mp.mpf(x.imag.mid().str(60,radius=False)))
def rho(sig,s,t):
    # first integral with v=(1-exp(i sig phi))/2 ; dv = -(i sig/2) exp(i sig phi) dphi ; remove end point singularity at phi=pi by phi=pi-x^k
    k=12
    def g(x):
        ph=mp.pi-x**k
        c=mp.sin(x**k/2)            # cos(phi/2)
        return mp.exp((t-1)*(mp.log(c)+1j*sig*ph/2))*mp.exp(1j*sig*ph*(s-1))*(-0.5j*sig)*mp.exp(1j*sig*ph)*k*x**(k-1)
    X=mp.pi**(mp.mpf(1)/k)
    I1=mp.quad(g,[0,X/4,X/2,0.75*X,0.9*X,X])
    def h(x):
        v=1-x**k
        return mp.exp((t-1)*k*mp.log(x)+(s-1)*mp.log(1-v/2))*k*x**(k-1)
    I2=mp.quad(h,[0,0.25,0.5,0.75,0.9,1])
    return (I1+I2/2)/3
