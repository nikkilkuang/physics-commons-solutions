#!/usr/bin/env python3
"""Numerical evidence for part B.4: even zero-dipole solutions of (B1)-(B4) at lambda=1, Lambda=-1 (minimal gauged supergravity).
Collocation in t=x^2 on [0,1] (Chebyshev nodes).  Unknowns: theta, ln Gamma, ln F, psi  with Q=(1-x^2)theta, Phi=Phi*+(1-x^2)psi, and Phi*.
One solution is found by random starts (fixed seed), then continued in Gamma(0), then refined to N=28,36,48.
Printed checks that are NOT imposed: the first-order constraint, and the exact identity 2 Lambda int Gamma (Phi-Phi*) = Phi*(|Q'(-1)|+|Q'(1)|)."""
import numpy as np, sys, warnings; warnings.filterwarnings('ignore')
lam=1.0; l=1.0; mu=2*lam/np.sqrt(3)
def cheb01(N):
    k=np.arange(N+1); y=np.cos(np.pi*k/N); c=np.r_[2,np.ones(N-1),2]*(-1)**k
    X=np.tile(y,(N+1,1)).T; dX=X-X.T; D=np.outer(c,1/c)/(dX+np.eye(N+1)); D-=np.diag(D.sum(1)); return 2*D,(1+y)/2
class S:
    def __init__(s,N): s.N=N; s.n=N+1; s.D,s.t=cheb01(N)
    def split(s,Y): n=s.n; return Y[:n],Y[n:2*n],Y[2*n:3*n],Y[3*n:4*n],Y[4*n]
    def res(s,Y,G0):
        th,U,V,ps,P0=s.split(Y); t=s.t; w=1-t; D=s.D; G=np.exp(U); F=np.exp(V); P=P0+w*ps; A1=P+P0; A2=P+2*P0
        c2=mu**2*w*ps**2*A1**2*F/th; b2=16*mu**2/9*w**2*ps**4*A2**2*G*F**2/th**2; cb=4*mu**2/3*w*ps**3*A1*A2*G*F**2/th**2; cP=2*mu**2*P*ps*A1*F/th
        Pt=D@P; gA=G*F*4*t*Pt**2; Qt=-th+w*(D@th); Q=w*th; dx2=lambda f: 2*(D@f)+4*t*(D@(D@f))
        r1=2*Qt+4*t*(D@Qt)+2-6*l*G
        r2=Q*dx2(V)+4*t*Qt*(D@V)-(2*l*G-(4/3*P**2/G-4/3*gA+8/3*c2+b2))
        r3=Q*dx2(U)+4*t*Qt*(D@U)-(-2+2*l*G+w*th/(G**2*F)+8/3*P**2/G+4/3*gA+4/3*c2)
        r4=G*F*(4*t*(D@U+D@V)*Pt+2*Pt+4*t*(D@Pt))+P/G+cP+cb
        return np.concatenate([r1,r2,r3,r4,[U[-1]-np.log(G0)]])
    def newton(s,Y,G0,tol=1e-10,maxit=40,damp=0.5):
        h=1e-30
        for it in range(maxit):
            r=s.res(Y,G0); nr=np.abs(r).max()
            if not np.isfinite(nr): return Y,False,nr
            if nr<tol: return Y,True,nr
            n=len(Y); J=np.empty((n,n)); Yc=Y.astype(complex)
            for i in range(n): Yc[i]+=1j*h; J[:,i]=s.res(Yc,G0).imag/h; Yc[i]=Y[i]
            try: dY=np.linalg.solve(J,-r)
            except Exception: return Y,False,nr
            m=np.abs(dY).max(); Y=Y+(damp/m if m>damp else 1.0)*dY
        nr=np.abs(s.res(Y,G0)).max(); return Y,nr<1e-8,nr
    def coef(s,a): return np.polynomial.chebyshev.chebfit(2*s.t-1,a,s.N)
    def tail(s,Y): return max(np.abs(c[-3:]).max()/np.abs(c).max() for c in map(s.coef,s.split(Y)[:4]))
    def interp(s,Y,M): o=S(M); return np.concatenate([np.polynomial.chebyshev.chebval(2*o.t-1,s.coef(a)) for a in s.split(Y)[:4]]+[[Y[-1]]])
    def integral(s,f): x,w=np.polynomial.legendre.leggauss(80); return (w*np.polynomial.chebyshev.chebval(2*x**2-1,s.coef(f))).sum()
    def constraint(s,Y):       # Q*constraint/(G^2 p^2), regular form
        th,U,V,ps,P0=s.split(Y); t=s.t; w=1-t; D=s.D; G=np.exp(U); F=np.exp(V); P=P0+w*ps; Q=w*th; Qt=-th+w*(D@th); Lu,Lv,Pt=D@U,D@V,D@P; pq=Qt-Q*(Lu+Lv)
        return (4-6*l*G)*Q-mu**2*16/9*w**3*ps**4*(P+2*P0)**2*G*F**2/th-4*Q*mu**2*w*ps**2*(P+P0)**2*F/th+4*t*pq*Qt-16*Q*t*Pt**2*G*F-4*t*pq**2+8*t*Lu*Qt*Q-4*t*Lu*pq*Q-Q*Q/(G*G*F)-4*P**2/G*Q-4*t*Q*Q*Lu**2
if __name__=='__main__':
    s=S(14); y=2*s.t-1; T=[np.cos(k*np.arccos(np.clip(y,-1,1))) for k in range(6)]; rng=np.random.default_rng(11); g=0.30
    for trial in range(400):
        rf=lambda a: sum(a*rng.normal()/(1+k)**1.5*T[k] for k in range(1,5))
        th=np.exp(np.log(10**rng.uniform(-1.3,0.2))+rf(0.3)); U=np.log(g)+rf(0.4); V=np.log(th.mean()/(4*g*g))+rf(0.4)+0.5*rng.normal()
        ps=rng.uniform(-1.3,1.3)*np.sqrt(g)*np.exp(rf(0.4)); Y,ok,nr=s.newton(np.concatenate([th,U,V,ps,[rng.uniform(-0.6,0.6)]]),g,tol=1e-9)
        if ok and s.split(Y)[0].min()>0 and s.tail(Y)<1e-3: break
    else: print('no solution found'); sys.exit(1)
    print('starting solution found after',trial+1,'random starts'); s2=S(24); Y=s.interp(Y,24); base={}
    for path in ((0.30,0.25),(0.30,0.40)):
        Z=Y.copy()
        for g in np.linspace(path[0],path[1],11):
            Z,ok,nr=s2.newton(Z,g); assert ok,(g,nr)
            base[round(g,3)]=Z.copy()
    for g in (0.25,0.30,0.35,0.40):
        for M in (28,36,48):
            o=S(M); Z,ok,nr=o.newton(s2.interp(base[g],M),g,tol=1e-11); th,U,V,ps,P0=o.split(Z); w=1-o.t
            lhs=-2*o.integral(np.exp(U)*w*ps); rhs=P0*4*th[0]
            print(f"G(0)={g:.2f} N={M} tail={o.tail(Z):.0e} Phi*={P0:.12f} Phi(0)={P0+ps[-1]:.12f} F(0)={np.exp(V[-1]):.10f} G(1)={np.exp(U[0]):.12f} Q(0)={th[-1]:.12f} |constraint|<{np.abs(o.constraint(Z)).max():.0e} identity {lhs:.10f}={rhs:.10f} min(theta)={th.min():.3f}")
