#!/usr/bin/env python3
"""Part K, tests on solutions.
usage: thmK_tests.py flat     the extremal dipole ring with Lambda=0 (Emparan, hep-th/0402149, eq. (magnetic) with N=3, nu=0; exact numbers mu=1/2, lambda=13/14, R=1)
       thmK_tests.py ads      inhomogeneous purely magnetic near-horizon geometries S1xS2 with Lambda<0 (collocation): Lemma K3 and the sign changes of |xi|^2 at the horizon"""
import os
for q in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ.setdefault(q,'4')
import sys, numpy as np
def flat():
    import sympy as sp
    t,x,y,ph,ps,r=sp.symbols('t x y phi psi r',real=True); X=[t,x,y,ph,ps]; mu=sp.Rational(1,2); lam=sp.Rational(13,14); F=lambda s:1+lam*s; G=lambda s:1-s**2; H=lambda s:1-mu*s
    print('balance condition (1+lam)/(1-lam)=((1+mu)/(1-mu))^3:',(1+lam)/(1-lam)==((1+mu)/(1-mu))**3)
    C=lam*sp.sqrt((1+lam)/(1-lam)); w=C*(1+y)/F(y); pre=-F(y)/F(x)*H(x)/H(y); con=F(x)*H(x)*H(y)**2/(x-y)**2
    g=sp.zeros(5); g[0,0]=pre; g[0,4]=g[4,0]=pre*w; g[4,4]=pre*w**2-con*G(y)/(F(y)*H(y)**3); g[1,1]=con/G(x); g[2,2]=-con/G(y); g[3,3]=con*G(x)/(F(x)*H(x)**3)
    A=sp.sqrt(3)/2*sp.sqrt(mu**2*(1-mu)/(1+mu))*(1+x)/H(x)                       # their A divided by 2 (they use F^2/4, we use F^2)
    gi=g.inv(); Gam=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(5))/2 for c in range(5)] for b in range(5)] for a in range(5)]
    for p in ({x:sp.Rational(1,5),y:sp.Rational(-7,2)},{x:sp.Rational(-3,4),y:sp.Rational(-9,8)}):
        e=lambda s: sp.N(s.subs(p),30); Gn=[[[e(Gam[a][b][c]) for c in range(5)] for b in range(5)] for a in range(5)]; dG=[[[[e(sp.diff(Gam[a][b][c],q)) if q in (x,y) else 0 for q in X] for c in range(5)] for b in range(5)] for a in range(5)]
        R=sp.Matrix(5,5,lambda b,c: sum(dG[a][b][c][a]-dG[a][b][a][c]+sum(Gn[a][a][d]*Gn[d][b][c]-Gn[a][c][d]*Gn[d][b][a] for d in range(5)) for a in range(5)))
        f=sp.zeros(5); f[1,3]=e(sp.diff(A,x)); f[3,1]=-f[1,3]; g0,gi0=g.applyfunc(e),gi.applyfunc(e); FF=f*gi0*f.T; F2=sum(f[i,j]*(gi0*f*gi0.T)[i,j] for i in range(5) for j in range(5))
        print('field equations at (x,y)=(%s,%s): residual %.1e, size of Ric %.1e'%(p[x],p[y],max(abs(q) for q in R-2*(FF-g0*F2/6)),max(abs(q) for q in R)))
    kap=lambda q,s,s0,num: sp.simplify(sp.limit(num/((s-s0)**2*4*q),s,s0)); print('(d|K|/ds)^2 at the axes x=+1, x=-1 (d_phi) and y=-1 (d_psi):',[kap(g[1,1],x,s0,g[3,3]) for s0 in (1,-1)],sp.simplify(sp.limit((g[4,4]-g[0,4]**2/g[0,0])/((y+1)**2*4*g[2,2]),y,-1)))
    Om=-1/sp.limit(w,y,-sp.oo); P=sp.factor(g[0,0]+2*Om*g[0,4]+Om**2*g[4,4]); Y=sp.factor(g[0,4]+Om*g[4,4]); Z=g[4,4]; D=sp.simplify(g[0,4]**2-g[0,0]*Z)
    T=lambda e,j: sp.factor(sp.simplify(sp.diff(sp.simplify(e.subs(y,-1/r)),r,j).subs(r,0)/sp.factorial(j)))
    print('xi=d_t+Omega d_psi, r=-1/y: |xi|^2 at orders r^0, r^1:',T(P,0),T(P,1),'; g(xi,d_psi) at order r^0:',T(Y,0)); F0,k1=T(P,2),T(Y,1); U=sp.factor(-F0/k1); print('U(x) = lim u/r =',U)
    Z0,D2=T(Z,0),T(D,2); j2=sp.factor(sp.simplify((g[1,1]*g[3,3]).subs(y,-1/r)).subs(r,0)*Z0)      # D=C^2 Gamma Z r^2; Q=Gamma Z |d_1|^2, so (dx_(D1)/dx)^2 = g_xx Q/Gamma = g_xx |d_1|^2 Z
    print('near-horizon geometry: Gamma/Z proportional to',sp.factor(D2/Z0**2),'; (dx_(D1)/dx)^2 =',j2)
    z=[q for q in sp.Poly(sp.numer(sp.together(U)),x).nroots() if abs(sp.im(q))<1e-12 and abs(q)<=1]; print('zeros of U in [-1,1]:',z,'; U at the pole of the inner axis x=1: %.4f, at the pole of the outer axis x=-1: %.4f'%(U.subs(x,1),U.subs(x,-1)))
    u=-P/Y; W=sp.sqrt(D*g[3,3]); s=con/sp.sqrt(-G(x)*G(y)); E=sp.diff(s*W*Y**2/D*G(x)/con*sp.diff(u,x),x)+sp.diff(s*W*Y**2/D*(-G(y))/con*sp.diff(u,y),y); E1=s*W*Y**2/D*G(x)/con*sp.diff(u,x)
    print('div((Y^2/D) grad u) at two points:',['%.1e'%abs(sp.N(E.subs({x:a,y:b}),25)) for a,b in ((sp.Rational(1,3),-3),(sp.Rational(-3,5),sp.Rational(-3,2)))],' (size of one term %.1e)'%abs(sp.N(sp.diff(E1,x).subs({x:sp.Rational(1,3),y:-3}))))
    p_,y_,z_=[sp.lambdify((x,y),e,'numpy') for e in (P,Y,Z)]; ys=-(1+np.logspace(-3,3,61)); xs=np.linspace(-1,1,4003)[1:-1]; N=[]; ok=True
    for b in ys: v=p_(xs,b); N.append(int((np.diff(np.sign(v))!=0).sum())); ok&=bool((np.sign(float(k1.subs(x,0)))*y_(xs,b)>0).all() and (z_(xs,b)>0).all())
    print('g(xi,d_psi) of one sign and |d_psi|^2>0 on the grid (61 curves y=const, -1001<=y<=-1.001):',ok,'; number of sign changes of |xi|^2 along these curves:',sorted(set(N)))
    print('|xi|^2 on the inner axis x=1: maximum %.2e; on the outer axis x=-1: positive for %d of 61 values of y'%(p_(1.0,ys).max(),int((p_(-1.0,ys)>0).sum())))
def ads():
    N=60; n=N+1; i0=N//2; x=-np.cos(np.pi*np.arange(n)/N); c=np.ones(n); c[0]=c[-1]=2; c*=(-1.)**np.arange(n); XX=np.tile(x,(n,1)).T; D=np.outer(c,1/c)/(XX-XX.T+np.eye(n)); D-=np.diag(D.sum(1)); S=1-x*x
    leg=np.polynomial.legendre; che=np.polynomial.chebyshev; gx,gw=leg.leggauss(200); ip=lambda v,t: che.chebval(t,che.chebfit(x,v,N))
    def res(u,l,eps):
        g,z,q=u[:n],u[n:2*n],u[2*n:3*n]; C2,k2,c2=u[3*n:]; G=np.exp(g); Z=np.exp(z); Q=S*q; Qx=S*(D@q)-2*x*q; Qxx=S*(D@(D@q))-4*x*(D@q)-2*q; kG=l*G+2*c2/(3*G*Z)                      # kappa Gamma, F^2 = 2c^2/(Gamma^2 Z)
        return np.concatenate([Q*(D@(D@g))+Qx*(D@g)-(2*kG-2*C2+k2*Z/G),Q*(D@(D@z))+Qx*(D@z)-(2*kG-k2*Z/G),Qxx-6*l*G+2*C2,[g[i0],z[i0],Z[-1]-1-eps,q[0]/(G[0]*np.exp(z[0]/2))-q[-1]/(G[-1]*np.exp(z[-1]/2))]])
    def newton(u,l,eps):
        for it in range(40):
            with np.errstate(all='ignore'): m=abs(res(u,l,eps)).max()
            if m<1e-11 or not m<1e6: break
            J=np.array([res(u.astype(complex)+1e-30j*(np.arange(len(u))==i),l,eps).imag/1e-30 for i in range(len(u))]).T; u=u-np.linalg.lstsq(J,res(u,l,eps),rcond=1e-13)[0]
        return u,m
    for L in (2,3,5):       # L=2: symmetric under x->-x (then the integral vanishes trivially); L=3, 5: no reflection symmetry
        J_=L*(L+1); H=4*J_/(4+J_); l=(H-4/3)/2; PL=leg.legval(x,[0]*L+[1]); print('branch from BTZxS2 at h^2=4L(L+1)/(4+L(L+1))=%.5f, L=%d (normalisation Gamma=Z=1 at x=0, |Lambda|=%.5f fixed)'%(H,L,l))
        for sg in (1,-1):
            u=np.concatenate([0*x,0*x,(H-3*l)*np.ones(n),[H,H,1.0]]); first=True
            for eps in sg*np.array([0.01,0.03,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,1.,1.5,2.,3.,4.,6.]):
                if eps<=-0.9: break
                if first: u[n:2*n]+=eps*(PL-PL[i0])/(1-PL[i0]); first=False
                v,m=newton(u.copy(),l,eps)
                if not m<1e-9: print('  Z(1)=%.2f: Newton iteration does not converge, branch left'%(1+eps)); break
                u=v; g,z,q=u[:n],u[n:2*n],u[2*n:3*n]; C2,k2,c2=u[3*n:]; G,Z=np.exp(g),np.exp(z); y=S*q*(D@(g-z)); f=ip(G,gx)*ip(y,gx); U=C2*G-k2*Z; s=np.sign(ip(U,np.linspace(-1,1,4001)))
                if round(abs(eps),3) in (0.1,0.3,0.5,0.8,2.,6.): print('  Z(1)=%5.2f: C^2=%8.5f k^2=%8.5f c^2=%8.5f | int Gamma y dx = %8.1e, int Gamma|y| dx = %.1e | sign changes of C^2 Gamma-k^2 Z: %d | d|d_1|/ds at the poles %.8f %.8f | residual %.0e'%(1+eps,C2,k2,c2,(gw*f).sum(),(gw*abs(f)).sum(),int((np.diff(s)!=0).sum()),q[0]/(G[0]*Z[0]**.5),q[-1]/(G[-1]*Z[-1]**.5),m))
if __name__=='__main__': {'flat':flat,'ads':ads}[sys.argv[1]]()
