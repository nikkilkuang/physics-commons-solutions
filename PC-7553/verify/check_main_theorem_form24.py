"""Second part of check_main_theorem.py (same author, same random metrics):
(i) the deformation formulas (5.1), (5.2) at finite departure from equilibrium, on a surface that is not marginal, and the adjointness of the
    two measured variations;
(ii) the first variation of (6.3) with the entropy form (2.4); it must be that of (2.3), printed by check_main_theorem.py for the same seed.

usage: check_main_theorem_form24.py seed N eps
"""
import sys, numpy as np
seed=sys.argv[1]; Narg=sys.argv[2]; e0=float(sys.argv[3])
sys.argv=['x',seed,Narg]
from check_main_theorem import *
e=e0; P=cut(e0); s=surf(P,e); L,Ld=ops(s); ph=1+0.3*np.cos(xf+yf)-0.4*np.sin(yf); d=2e-3
def fd(vec,key,lam):
    r={}
    for j in (-2,-1,1,2):
        Ph,vt=geod(P,s['Ga'],vec,j*d*lam); r[j]=surf(Ph,e,**{('ell' if key=='th' else 'kay'):vt},curv=False)[key]
    return (8*(r[1]-r[-1])-(r[2]-r[-2]))/(12*d)
A=fd(s['l'],'th',ph); B=fd(s['k'],'thb',ph); W=s['sq']*dA0
print('N',N,'e',e,'seed',seed,'max|theta_k| %.3f max|theta_l| %.3f max|omega| %.3f'%(abs(s['th']).max(),abs(s['thb']).max(),abs(s['om']).max()))
print('  (5.1) max error %.2e of %.2f ;  (5.2) max error %.2e of %.2f'%(abs(A-L@ph).max(),abs(L@ph).max(),abs(B-Ld@ph).max(),abs(Ld@ph).max()))
f1=np.cos(xf-yf)+0.2; print('  adjointness of measured variations: %.3e (terms of size %.2f)'%(np.sum(W*f1*fd(s['l'],'th',ph))-np.sum(W*ph*fd(s['k'],'thb',f1)),abs(np.sum(W*f1*fd(s['l'],'th',ph)))))
# (ii) formula (2.4)
divP_v=jax.jit(jax.vmap(divP,in_axes=(0,None))); P_v=jax.jit(jax.vmap(Pup,in_axes=(0,None)))
def F24(Phi,e,Vsc):
    s=surf(Phi,e); G=s['G']; E=np.asarray(P_v(jnp.array(Phi),e)); D=np.asarray(divP_v(jnp.array(Phi),e))
    kl=np.einsum('pab,pb->pa',G,s['k']); ll=np.einsum('pab,pb->pa',G,s['l']); n=np.einsum('pa,pb->pab',kl,ll)-np.einsum('pa,pb->pab',ll,kl)
    tl=np.einsum('pab,pAb->pAa',G,s['t'])
    XA=np.einsum('pcd,pcdea,pe->pa',n,E,kl)                 # X^a = n_cd E^{cdea} k_e
    XA=np.einsum('pAB,pBa,pa->pA',s['qi'],tl,XA)            # X^A upper
    dV=np.stack([DD[A]@Vsc for A in range(2)],1)
    # nabla_f E^{cdef} k_e : divergence on the 4th slot.  E^{cdef}=-E^{cdfe}; divP[a,b,d]=D_c P^{abcd} (3rd slot)
    dE=-D
    t3=np.einsum('pcd,pcde,pe->p',n,dE,kl)
    KU=np.einsum('pAC,pCD,pDB->pAB',s['qi'],s['K'],s['qi'])
    Ekabl=np.einsum('pabcd,pa,pAb,pBc,pd->pAB',E,kl,tl,tl,ll)
    integrand=-np.einsum('pabcd,pab,pcd->p',E,n,n)+2*np.einsum('pA,pA->p',XA,Vsc[:,None]*s['om']+dV)-2*Vsc*t3-4*Vsc*np.einsum('pAB,pAB->p',Ekabl,KU)
    return 2*np.pi*np.sum(s['sq']*integrand)*dA0
def S24(e):
    PhT,sT,U,r=marginal(cut(e),e); VT=np.linalg.solve(ops(sT)[1],sT['thb']); return F24(PhT,e,VT)
h=2e-3; dS=(8*(S24(h)-S24(-h))-(S24(2*h)-S24(-2*h)))/(12*h); print('  (2.4): S(0) = %.10f, dS/de = %.10f'%(S24(0.),dS))
print('time %.0fs'%(time.time()-t0))
