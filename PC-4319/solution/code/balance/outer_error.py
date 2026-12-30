"""Checks of the explicit approximate solution (solution.md, Section 5):
 (1) exact formula for Ein+3g of the outer metric N = V0 phi/psi, u = psi Phi^(-1/2), psi = 1+mu_+ H, phi = 1-mu_- H;
 (2) matching: g_out - g_in = 2B^2 gamma z3 dtau^2 + l0 z3 |dz|^2 + O(rho^2 + mD);
 (3) weighted norms: sup w^{2-nu}|E| / eps_m stays bounded as m -> 0 (nu = -1/10)."""
import sys, numpy as np
from jets import *; from pairing_numeric import config, setup, metric
rng=np.random.default_rng(1); I=np.eye(3,dtype=np.longdouble)[None]; ld=np.longdouble
def outer(S,X):
    x=Jet.coords(X); r2=x[0]*x[0]+x[1]*x[1]+x[2]*x[2]; Phi=1+r2*ld(.25); V0=(1-r2*ld(.25))/Phi; H=Jet.const(0,len(X))
    for q in S['P']*S['R']:
        H=H+ld(.5)/((x[0]-q[0])*(x[0]-q[0])+(x[1]-q[1])*(x[1]-q[1])+(x[2]-q[2])*(x[2]-q[2])).pow(ld(.5))
    psi=1+S['mp']*H; ph=1-S['mm']*H; return Phi,V0,H,psi,ph
e=lambda a:a[:,None,None]; oo=lambda a,b:a[:,:,None]*b[:,None,:]; sym=lambda a,b:oo(a,b)+oo(b,a)
def formula(S,X):
    Phi,V0,H,psi,ph=outer(S,X); u=psi*Phi.pow(-ld(.5)); N=V0*ph/psi
    a0=-.5*Phi.g/Phi.f[:,None]; b0=V0.g/V0.f[:,None]+a0; ap=psi.g/psi.f[:,None]; bp=ph.g/ph.f[:,None]
    F=(-(S['mp']-S['mm'])*H.h+2*S['mp']*S['mm']*(e(H.f)*H.h-3*oo(H.g,H.g)+e(dot(H.g,H.g))*I))/e(ph.f*psi.f)
    C=-(sym(ap,a0)+sym(bp,b0))+3*(sym(ap,b0)+sym(a0,bp))+e(2*dot(ap,a0)+2*dot(bp,b0)-2*dot(ap,b0)-2*dot(a0,bp))*I
    Eij=F+C+3*e((psi.f**4-1)/Phi.f**2)*I
    Ett=N.f**2*(3*(1-psi.f**-4)-4*psi.f**-5*Phi.f*dot(psi.g,Phi.g))
    return N,u,Ett,Eij
P=config('tetra'); ok=ok2=ok3=True
for m in(1e-3,1e-6,1e-9):
    S=setup(P,ld(m),ld(.9)); X=np.concatenate([(rng.normal(size=(200,3))*float(S['R'])),rng.normal(size=(200,3))*.2]).astype(ld)
    N,u,Ett,Eij=formula(S,X); T,E=einstein(N,u); sc=1+np.abs(u.h).max(axis=(1,2))+np.abs(N.h).max(axis=(1,2))
    d=max(float((np.abs(T-Ett)/sc).max()),float((np.abs(E-Eij).max(axis=(1,2))/sc).max())); ok&=d<1e-15; print(f'(1) m={m:.0e}: max relative deviation from the exact outer formula {d:.1e}')
for m in(1e-6,1e-9,1e-12):
    S=setup(P,ld(m),ld(.9)); R,mu,c=S['R'],S['mu'],S['c']; D=(S['sig']*S['m'])**(ld(1)/3); p=P[0]
    v=rng.normal(size=(400,3)).astype(ld); v/=np.sqrt((v**2).sum(1))[:,None]; rho=S['r1']*(1+rng.random(400).astype(ld)); Z=v*rho[:,None]; X=P[0]*R+Z
    Phi,V0,H,psi,ph=outer(S,X); A1=(1-mu*c)**-2/S['Phi']; B=S['V0']*(1-mu*c)/(1+mu*c); hh=mu/2/rho
    et=(V0.f*ph.f/psi.f)**2-B**2*((1-hh)/(1+hh))**2; es=psi.f**4/Phi.f**2-A1**2*(1+hh)**4
    gam=-R/(1-R**4/16)+mu*S['sig']/R**2; z3=Z@p; b=rho**2+m*D
    l0=(es*z3).sum()/(z3*z3).sum()
    ok2&=float((abs(et-2*B**2*gam*z3)/b).max())<5 and float((abs(es-l0*z3)/b).max())<5 and abs(float(l0/D))<10 and abs(float(B/(4*mu*A1)*4*m)-1)<1e-15
    print(f'(2) m={m:.0e}: |e_tt-2B^2 gamma z3|/(rho^2+mD) <= {float((abs(et-2*B**2*gam*z3)/b).max()):.3f}, spatial remainder/(rho^2+mD) <= {float((abs(es-l0*z3)/b).max()):.3f}, l0/D = {float(l0/D):.3f}; kappa*4m = {float(B/(4*mu*A1)*4*m):.15f}')
nu=-.1
for m in(1e-6,1e-9,1e-12,1e-15):
    S=setup(P,ld(m),ld(.9)); D=(S['sig']*S['m'])**(ld(1)/3); eps=D*S['r1']**(1-nu); n=6000
    v=rng.normal(size=(n,3)).astype(ld); v/=np.sqrt((v**2).sum(1))[:,None]; t=np.exp(np.log(float(S['mu'])*.6)+rng.random(n)*(np.log(.3)-np.log(float(S['mu'])*.6))).astype(ld)
    X=P[0]*S['R']+v*t[:,None]; keep=np.min([np.sqrt(((X-q)**2).sum(1)) for q in P[1:]*S['R']],axis=0)>=t; X=X[keep]; t=t[keep]
    N,u,*_=metric(S,X); T,E=einstein(N,u); nE=np.sqrt((T/N.f**2)**2+np.einsum('nij,nij->n',E,E)/u.f**8); w=m+t; ok3&=float((w**(2-nu)*nE).max()/eps)<300
    print(f'(3) m={m:.0e}: sup w^(2-nu)|E|/eps = {float((w**(2-nu)*nE).max()/eps):.3f}  (inner {float((w**(2-nu)*nE)[t<S["r1"]].max()/eps):.3f}, annulus {float((w**(2-nu)*nE)[(t>=S["r1"])&(t<=2*S["r1"])].max()/eps):.3f}, outer {float((w**(2-nu)*nE)[t>2*S["r1"]].max()/eps):.4f})')
print('exact outer formula:', 'OK' if ok else 'FAILED')
print('first-order expansion at a hole (Lemma 5.1(b)), ratios bounded by 5, l0/D by 10:', 'OK' if ok2 else 'FAILED')
print('weighted norm of E over eps_m bounded by 300 (Lemma 5.2(d)):', 'OK' if ok3 else 'FAILED')
