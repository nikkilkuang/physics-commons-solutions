"""Fourth part of check_main_theorem.py (same author, same random metrics): (6.4) in GR, off shell, at finite departure.
S[g;C] = A[T(C)]/4, and the last term of (6.4) vanishes because of the clock equation, so
   d/ds A[T(C_s)]/4 = 1/4 int_T f V_T ( R_kk + K.K ) dA ,   C_s = C displaced by s f k,   f constant along the generators of N_C.
Controls: V replaced by 1.1 V, or by the solution of L V = theta_l.

usage: check_main_theorem_balance.py seed N eps
"""
import sys, numpy as np
sd,Narg,ee=sys.argv[1],sys.argv[2],float(sys.argv[3]); sys.argv=['x',sd,Narg,'0,0,0']
from check_main_theorem import *
def geo_exact(Phi,k,lam,e,n=10):
    X=Phi.copy(); w=k.copy(); h=(lam/n)[:,None]
    acc=lambda X,w:-np.einsum('pabc,pb,pc->pa',np.asarray(Gam_v(jnp.array(X),e)),w,w)
    for i in range(n):
        k1,l1=w,acc(X,w); k2,l2=w+h/2*l1,acc(X+h/2*k1,w+h/2*l1); k3,l3=w+h/2*l2,acc(X+h/2*k2,w+h/2*l2); k4,l4=w+h*l3,acc(X+h*k3,w+h*l3)
        X=X+h/6*(k1+2*k2+2*k3+k4); w=w+h/6*(l1+2*l2+2*l3+l4)
    return X,w
def marg(PhC,e,ell):
    U=np.zeros(len(PhC))
    for it in range(15):
        Ph,lt=geo_exact(PhC,ell,U,e); st=surf(Ph,e,ell=lt); r=abs(st['th']).max()
        if r<1e-12: break
        U=U-np.linalg.solve(ops(st)[0],st['th'])
    return Ph,st,U,r
C=cut(ee); s0=surf(C,ee); f=1+0.4*np.cos(xf)-0.3*np.sin(xf+yf)
P,sT,U,r=marg(C,ee,s0['l']); L,Ld=ops(sT); V=np.linalg.solve(Ld,sT['thb']); Vw=np.linalg.solve(L,sT['thb'])
Rm=np.asarray(riem_v(jnp.array(P),ee)); Gi=np.linalg.inv(sT['G']); Ric=np.einsum('pac,pabcd->pbd',Gi,Rm); Rkk=dot(Ric,sT['k'],sT['k'])
KK=np.einsum('pAC,pBD,pAB,pCD->p',sT['qi'],sT['qi'],sT['K'],sT['K']); W=sT['sq']*dA0
rhs=lambda V:0.25*np.sum(W*f*V*(Rkk+KK))
def A(s):
    Cs,_=geo_exact(C,s0['k'],s*f,ee); ss=surf(Cs,ee); Ph,st,_,_=marg(Cs,ee,ss['l']); return 0.25*np.sum(st['sq'])*dA0
h=4e-3; lhs=(8*(A(h)-A(-h))-(A(2*h)-A(-2*h)))/(12*h)
print('seed',sd,'N',N,'e',ee,': max|theta_k| on C %.3f, |U| max %.3f, V in [%.3f,%.3f], max|K_AB on T| %.3f'%(abs(s0['th']).max(),abs(U).max(),V.min(),V.max(),abs(sT['K']).max()))
print('  d/ds A[T]/4 = %.10f ; right side of (6.4) = %.10f ; difference %.1e ; controls: 1.1V %.1e, L instead of L^dagger %.1e'%(lhs,rhs(V),lhs-rhs(V),lhs-rhs(1.1*V),lhs-rhs(Vw)))
print('time %.0fs'%(time.time()-t0))
