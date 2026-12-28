#!/usr/bin/env python3
"""Numerical solution of the planar-symmetric vacuum collapse launched by a short boundary kick.
Unknowns: Y(v,z), mu(v) with B = beta + z beta' + z^3 q,  2q+z q_z = Y  (see solution.md, Sec. 3).
Chebyshev collocation in zeta=z/Z(v), Z(v)=zstar+0.6*max(delta-v,0) (no inflow at the outer edge), DOP853 in v.
Checks: (i) mu(after kick) -> int b''^2 = 1/2 ; (ii) size of q after the kick ~ delta^{3/2};
(iii) convergence to the black brane F=1-z^3 ; (iv) constraint (3) residual at an interior point.
Usage: python3 planar_collapse.py [N] [hfac]
"""
import sys, numpy as np
from scipy.integrate import solve_ivp, quad
N=int(sys.argv[1]) if len(sys.argv)>1 else 36
hfac=float(sys.argv[2]) if len(sys.argv)>2 else 1e-3      # finite-difference step (in units of delta) for the constraint residual
zstar=2.6; vend=3.0
# ---- kick profile b(s)=A exp(-1/(s(1-s))) , normalised int b''^2 ds = 1/2
import sympy as sp
s=sp.symbols('s'); e=sp.exp(-1/(s*(1-s)))
raw=[sp.lambdify(s,sp.diff(e,s,k),'numpy') for k in range(4)]
def safe(f,x): return float(f(x)) if 1e-3<x<1-1e-3 else 0.0
I=quad(lambda x:safe(raw[2],x)**2,0,1,limit=400,epsabs=1e-14,epsrel=1e-12)[0]
A=np.sqrt(0.5/I)
b=[lambda x,k=k:A*safe(raw[k],x) for k in range(4)]
# ---- Chebyshev on [0,1]
k=np.arange(N+1); x=np.cos(np.pi*k/N); c=np.hstack([2,np.ones(N-1),2])*(-1)**k
Xm=np.tile(x,(N+1,1)).T; dX=Xm-Xm.T
D=np.outer(c,1/c)/(dX+np.eye(N+1)); D-=np.diag(D.sum(1)); ze=(x+1)/2; D=2*D      # d/dzeta, nodes ze (ze[0]=1,...,ze[N]=0)
Id=np.eye(N+1); zD=np.diag(ze)@D
inv=lambda a: np.linalg.inv(a*Id+zD)     # solves a u + z u_z = f   (scale invariant)
A2,A4,A1=inv(2),inv(4),inv(1)
def phi2(c):
    small=np.abs(c)<1e-3
    cc=np.where(small,1.0,c)
    return np.where(small,0.5+c/6+c*c/24,(np.exp(cc)-1-cc)/cc**2)
def fields(v,Y,mu,delta):
    Z=zstar+0.6*max(delta-v,0.0); z=Z*ze
    be=[delta**(1.5-j)*b[j](v/delta) for j in range(3)]    # beta,beta',beta''
    q=A2@Y; w=q+Y                                          # (z^3 q)_z = z^2 (q+Y)
    kk=2*be[1]*w+z**2*w**2; K=A4@kk; f2=-0.5*be[1]**2
    chi=f2*z**2-z**4*K; ch2=f2-z**2*K
    g=-K+ch2**2*phi2(chi); a1g=A1@g
    G=3*f2*z**2-3*z**4*a1g; F=1+G-2*mu*z**3
    Woz=2*mu+3*z*(g+a1g); Foz=2*f2*z-2*mu*z**2-z**3*(g+3*a1g)
    return Z,z,be,q,w,chi,F,Woz,Foz
def rhs(v,U,delta):
    Y,mu=U[:-1],U[-1]
    Z,z,be,q,w,chi,F,Woz,Foz=fields(v,Y,mu,delta)
    Yz=D@Y/Z; qz=D@q/Z
    L=F*Yz+(4*F-3*np.exp(chi))*qz+9*Foz*q
    Zp=-0.6 if v<delta else 0.0
    dY=0.5*L-0.5*be[1]*Woz+Zp*ze*Yz
    dmu=be[2]**2+1.5*be[1]**4-3*be[1]*q[-1]
    return np.append(dY,dmu)
def run(delta):
    U=np.zeros(N+2); out=[]
    for (a,bb,ms) in ((0,delta,delta/60),(delta,vend,0.05)):
        sol=solve_ivp(rhs,(a,bb),U,args=(delta,),method='DOP853',rtol=1e-10,atol=1e-13,max_step=ms,dense_output=True)
        assert sol.success,sol.message
        U=sol.y[:,-1]; out.append(sol)
    return out
def report(delta):
    s1,s2=run(delta)
    U1=s1.y[:,-1]; r={}
    Z,z,be,q,w,chi,F,_,_=fields(delta*(1+1e-14),U1[:-1],U1[-1],delta)
    r['mu_after']=U1[-1]; r['maxq_at_delta']=np.abs(q).max()
    mx=0; mF=0; mB=0
    for v in np.linspace(delta,vend,60):
        U=s2.sol(v); Z,z,be,q,w,chi,F,_,_=fields(max(v,delta*(1+1e-14)),U[:-1],U[-1],delta)
        mx=max(mx,np.abs(z**3*q).max()); mF=max(mF,np.abs(F-(1-z**3)).max()); mB=max(mB,np.abs(z**2*w).max())
    r['max|B|_after']=mx; r['max|B_z|_after']=mB; r['max|F-(1-z^3)|_after']=mF
    # constraint residual (3) at z=1 (independent of the evolution equations used for mu)
    res=0
    for v in np.linspace(delta*0.2,delta*0.8,7):
        h=delta*hfac
        def mB1(vv):
            U=s1.sol(vv); Z,z,be,q,w,chi,F,_,_=fields(vv,U[:-1],U[-1],delta)
            I1=lambda f: np.polynomial.chebyshev.chebval(2*1.0/Z-1,np.polynomial.chebyshev.chebfit(2*ze-1,f,N))
            m=(1-np.exp(-I1(chi))*I1(F))/2; B=be[0]+be[1]+I1(q); Bz=be[1]+I1(w); return m,B,Bz,I1(chi),I1(F)
        mp,Bp,*_=mB1(v+h); mm,Bm,*_=mB1(v-h); m0,B0,Bz,c0,F0=mB1(v)
        mv=(mp-mm)/(2*h); Bv=(Bp-Bm)/(2*h); res=max(res,abs(mv-Bv*np.exp(-c0)*(Bv-F0*Bz))/ (0.5/delta))
    r['rel.constraint_residual_z=1']=res
    return r
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    ds=[0.2,0.1,0.05,0.025]
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(report,ds))
    print('N =',N,' normalisation A =',A)
    keys=list(R[0]); print('delta   '+'  '.join(f'{k:>28s}' for k in keys))
    for d,r in zip(ds,R): print(f'{d:<7g} '+'  '.join(f'{r[k]:28.6e}' for k in keys))
    for k in keys[1:5]:
        print(f'observed order in delta for {k}:',[round(float(np.log2(R[i][k]/R[i+1][k])),3) for i in range(3)])
    print('observed order for |mu_after-1/2|:',[round(float(np.log2(abs(R[i]["mu_after"]-.5)/abs(R[i+1]["mu_after"]-.5))),3) for i in range(3)])
