"""Closed axisymmetric surface in Minkowski space with null mean curvature vector: independent numerical test.
Profile gamma(s) = (rho, z, t), unit speed: rho'^2 + z'^2 - t'^2 = 1.
Step 1: build the profile from a smooth function rho'(s) with rho' = 1 on the top cap, -1 on the bottom cap.
Step 2: put the surface in an explicit spacelike slice t = F(rho,z), compute g, K of the slice and H, tr_S K of the
        surface from these data only (no use of the construction), and test H = |tr_S K|.
"""
import numpy as np, mpmath as mp
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq

# --- smooth step: rho'(s) = 1 for s<=s1, -1 for s>=s1+L, symmetric about s1+L/2
s1, L = 1.0, 1.2
def bump_int(x):          # smooth monotone function 0->1 on [0,1], flat to all orders
    x=np.clip(x,0,1)
    return x
from functools import lru_cache
_N=20001
_x=np.linspace(0,1,_N)
with np.errstate(divide='ignore',over='ignore'):
    _b=np.where((_x>0)&(_x<1),np.exp(-1/np.maximum(_x,1e-300)-1/np.maximum(1-_x,1e-300)),0.0)
_c=np.concatenate([[0],np.cumsum((_b[1:]+_b[:-1])/2)])*(_x[1]-_x[0]); _tot=_c[-1]; _c/=_tot
def S(x): return np.interp(np.clip(x,0,1),_x,_c)
def rp(s): return 1-2*S((s-s1)/L)
def rpp(s):
    x=(s-s1)/L
    return np.where((x>0)&(x<1), -2/L*np.interp(np.clip(x,0,1),_x,_b)/_tot, 0.0)
send=2*s1+L
# rho
sol=solve_ivp(lambda s,y:[rp(s)],[0,send],[0.0],rtol=1e-12,atol=1e-14,dense_output=True,max_step=0.01)
rho=lambda s: sol.sol(s)[0]
print('rho at the bottom pole (should be 0):',rho(send))
sm=s1+L/2
# alpha on the annulus, alpha(sm)=0, alpha' = cos(alpha)/rho  -> gudermannian of int ds/rho
sola=solve_ivp(lambda s,y:[np.cos(y[0])/rho(s)],[sm,s1+L],[0.0],rtol=1e-12,atol=1e-14,dense_output=True,max_step=0.01)
def alpha(s):
    s=np.asarray(s,float); return np.where(s>=sm, sola.sol(np.clip(s,sm,s1+L))[0], -sola.sol(np.clip(2*sm-s,sm,s1+L))[0])
a0=float(alpha(s1+L)); print('alpha at the interface:',a0)
# cap slope p(s): must agree to all orders at s1 with tan(alpha)-sec(alpha) where alpha'=cos(alpha)/rho, rho=s on the cap
# exact solution on the cap: int ds/rho = log(s/s1): alpha_c(s) = gd( gd^-1(-a0) + log(s/s1) ),  p_match = tan - sec
gdinv=lambda a: np.arcsinh(np.tan(a)); gd=lambda u: np.arctan(np.sinh(u))
def pm(s):
    a=gd(gdinv(-a0)+np.log(np.maximum(s,1e-300)/s1)); return np.tan(a)-1/np.cos(a)
# tan-sec with alpha = gd(u): = sinh u - cosh u = -exp(-u) -> p_match = -exp(a0') s1/s, i.e. p_match = -C/s : harmonic log, Delta w = 0
C=-pm(s1)*s1; print('p at the interface:',pm(s1),' C=',C)
# cap: p = -(C/s) * chi(s), chi smooth increasing from 0 (near s=0, order >=2) to 1 for s>=0.9 s1  ->  p'+p/s = -(C/s) chi' <= 0
def chi(s): return S(s/(0.9*s1))
def p(s): return -C/np.maximum(s,1e-300)*chi(s)
def zp(s):
    s=np.asarray(s,float); a=alpha(np.clip(s,s1,s1+L))
    ann=-1/np.cos(a)+rp(s)*np.tan(a)
    return np.where(s<=s1,p(s),np.where(s>=s1+L,p(send-s),ann))
def tp(s):
    s=np.asarray(s,float); a=alpha(np.clip(s,s1,s1+L))
    ann=np.tan(a)-rp(s)/np.cos(a)
    return np.where(s<=s1,p(s),np.where(s>=s1+L,-p(send-s),ann))
ss=np.linspace(0,send,8001)
unit=rp(ss)**2+zp(ss)**2-tp(ss)**2-1
print('max |unit speed defect|:',np.abs(unit).max())
def cum(f): 
    v=f(ss); return np.concatenate([[0],np.cumsum((v[1:]+v[:-1])/2*(ss[1]-ss[0]))])
Z=cum(zp); T=cum(tp); Z-=0.5*(Z[0]+Z[-1])
print('poles z:',Z[0],Z[-1],' t:',T[0],T[-1],' equator rho,z,t:',rho(sm),np.interp(sm,ss,Z),np.interp(sm,ss,T))
# null mean curvature vector by finite differences of the profile
h=ss[1]-ss[0]
R=rho(ss)
def d1(v): return np.gradient(v,h,edge_order=2)
RP,ZP,TP=rp(ss),zp(ss),tp(ss)
Hr=rpp(ss)+(RP**2-1)/np.maximum(R,1e-12); Hz=d1(ZP)+RP*ZP/np.maximum(R,1e-12); Ht=d1(TP)+RP*TP/np.maximum(R,1e-12)
m=(ss>0.05)&(ss<send-0.05)
print('max |h|^2 (Lorentzian norm squared):',np.abs(Hr**2+Hz**2-Ht**2)[m].max(),'  max Euclidean size of h:',np.sqrt(Hr**2+Hz**2+Ht**2)[m].max())
# acausality of the surface: |t1-t2| < distance for all pairs (rotation: worst case same angle)
idx=np.arange(0,len(ss),20); RR,ZZ,TT=R[idx],Z[idx],T[idx]
D2=(RR[:,None]-RR[None,:])**2+(ZZ[:,None]-ZZ[None,:])**2; DT=np.abs(TT[:,None]-TT[None,:])
off=~np.eye(len(idx),dtype=bool)
print('max |dt|/dist over pairs:',(DT[off]/np.sqrt(D2[off])).max())
import os
_path=os.path.join(os.path.dirname(os.path.abspath(__file__)),'gah_profile.npz')
_data=dict(ss=ss,R=R,Z=Z,T=T,RP=RP,ZP=ZP,TP=TP,Hr=Hr,Hz=Hz,Ht=Ht,s1=s1,L=L,sm=sm)
if os.path.exists(_path):      # the stored profile is used by gah_slice_check.py; compare, do not overwrite
    _old=np.load(_path); _dev=max(float(np.abs(np.asarray(_old[k])-np.asarray(v)).max()) for k,v in _data.items())
    print('stored profile gah_profile.npz: maximal deviation from this run:',_dev); assert _dev<1e-8
else:
    np.savez(_path,**_data); print('profile written to gah_profile.npz')
