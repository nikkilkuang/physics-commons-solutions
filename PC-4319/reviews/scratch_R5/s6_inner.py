"""R5 script 6: checks of 5.2/5.3: g_in = M_*^2 g_S (Einstein tensor zero), T_a trace-free & in the kernel, exact formulas in Lemma 5.1 proof, at moderate m."""
import numpy as np
from glue import *
C=configs(); rng=np.random.default_rng(3)
def sph(n):
    v=rng.normal(size=(n,3)); return (v/np.sqrt((v**2).sum(1))[:,None]).astype(LD)
for name in ('3-gon','octa'):
    S=Glue(C[name],1e-3,0.9)
    rho=S.mu*(0.5+4*rng.random(400).astype(LD)); x=S.q[0]+rho[:,None]*sph(400); X=coord(x)
    N2,U=S.inner(X,0); Et,E=ein3(N2,U)
    print(name,'Ein(g_in)=0 (times mu^2):',float(np.abs(Et/N2.v-3).max()*S.mu**2),float(np.abs(E/U.v[:,None,None]-3*np.eye(3)).max()*S.mu**2))
    Tt,T=Ta(S,X,0); tr=Tt/N2.v+np.trace(T,axis1=1,axis2=2)/U.v
    print('  tr T_a (relative):',float(np.abs(tr).max()/np.abs(Tt/N2.v).max()))
    # A mu = m B
    print('  A mu - m B:',float(S.A*S.mu-S.m*S.B),' (5.1) residual',float(S.mu-S.m*(1-S.R**2/4)*(1-S.mu*S.c)**3/(1+S.mu*S.c)))
    # exact formulas (5.3) and for e
    rho=S.mu*4*np.exp(rng.random(300).astype(LD)*np.log(2*S.beta*S.D/(4*S.mu))) if 2*S.beta*S.D>4*S.mu else S.mu*(4+rng.random(300).astype(LD))
    x=S.q[0]+rho[:,None]*sph(300); X=coord(x); Hs=S.Hs(X); Ha=Hs[0].v; dH=sum(h.v for h in Hs)-Ha-S.c
    Xp=S.mu*dH/(1+S.mu*Ha); Xm=S.mu*dH/(1-S.mu*Ha)
    H=dH+S.c+Ha
    print('  (5.3):',float(np.abs(1+S.mup*H-(1+S.mu*Ha)*(1+Xp)/(1-S.mu*S.c)).max()),float(np.abs(1-S.mum*H-(1-S.mu*Ha)*(1-Xm)/(1+S.mu*S.c)).max()))
    No,Uo=S.outer(X); Ni,Ui=S.inner(X,0); r2=(x**2).sum(1); N0=(1-r2/4)/(1+r2/4)
    et=Ni.v*((N0/S.N0q)**2*((1-Xm)/(1+Xp))**2-1); es=S.A**2*(1+S.mu*Ha)**4*((S.Phiq/(1+r2/4))**2*(1+Xp)**4-1)
    print('  exact e formulas:',float(np.abs(No.v-Ni.v-et).max()),float(np.abs(Uo.v-Ui.v-es).max()))
    # gradient of H^(a) at q_a
    g=sum(-(S.q[0]-q)/(2*np.sqrt(((S.q[0]-q)**2).sum())**3) for q in S.q[1:]); print('  grad H^(a)(q_a)+sigma/(2R^2)p_a:',np.abs(g+S.sigma/(2*S.R**2)*S.P[0]).max()/ (S.sigma/(2*S.R**2)))
    print('  gamma/D vs s^-2-s:',float(S.gamma/S.D),float(S.s**-2-S.s),' sigma',float(S.sigma))
tri=Glue(C['3-gon'],1e-9,1.0); print('triangle bound (beta/4)^6 sigma^2 =',float((tri.beta/4)**6*tri.sigma**2))
for m in (8.0e-9,8.3e-9,8.5e-9): print(m,Glue(C['3-gon'],m,1.0).ok)
for n,P in C.items():
    S=Glue(P,1e-12,1.0); print(n,'sigma=%.6f'%float(S.sigma),'bound for m from 4 r1<=beta D: %.2e'%float((S.beta/4)**6*S.sigma**2))
