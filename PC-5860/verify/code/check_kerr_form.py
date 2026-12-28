"""Exact check of solution.md (1.2): extremal Kerr-(A)dS in horizon-regular co-rotating coordinates (v,R,x,phi), R=rhat:
 g_K=-(Delta/rho^2) varpi^2+2 varpi dR+rho^2 dx^2/p0+(p0/rho^2)( j(R^2+z)/(1+z) dphi - w(R^2-1) dv )^2 , varpi=B dv+(wj/(1+z))(1-x^2) dphi.
(a) Ric=lam g at rational points (outside, on and inside R=1);  symbolically in Q(w,x,R):  (b) g_K and g_NH (r=R-1) have the same g(K,.), the same dK_flat
and the same induced metric on R=1, so the horizon data (gamma,h) agree; (c) det of the (v,phi) block = -j^2 Delta p0;
(d) scaling limit R=1+eps r, v->v/eps is g_NH; (e) the first-order conformal-gauge seed used in kerr_deformation.py."""
import sys, time
import sympy as sp
from sympy import QQ, Rational as Q
from sympy.polys.fields import field
def comps(w,x,R,one):
    z=w*w; lam=3*(one-z)/(3+z); q=lam*z/3; E=z-lam; j=(3+z)/(3-z); k0=2*w/j; M=(1+z)**2/(3+z); B=1+z*x**2; rho2=R**2+z*x**2
    D=(R**2+z)*(1-lam*R**2/3)-2*M*R; p0=(1-x**2)*(1+q*x**2); Z=one*0
    va=[B,Z,Z,w*j/(1+z)*(1-x**2)]; dR=[Z,one,Z,Z]; u=[-w*(R**2-1),Z,Z,j*(R**2+z)/(1+z)]; h=[-k0*(R-1),Z,Z,one]; R4=range(4)
    g=[[-D/rho2*va[a]*va[b]+va[a]*dR[b]+dR[a]*va[b]+p0/rho2*u[a]*u[b] for b in R4] for a in R4]; g[2][2]=g[2][2]+rho2/p0
    n=[[j**2*p0/B*h[a]*h[b] for b in R4] for a in R4]; n[0][0]=n[0][0]-E*B*(R-1)**2; n[0][1]=n[0][1]+B; n[1][0]=n[1][0]+B; n[2][2]=n[2][2]+B/p0
    return g,n,dict(z=z,lam=lam,E=E,j=j,D=D,p0=p0,B=B,q=q,rho2=rho2,k0=k0)
def points():
    from check_typeD import curvature
    v,R,x,f=sp.symbols('v R x phi')
    for w0,x0,R0 in ((Q(4,5),Q(1,3),Q(3,2)),(Q(13,10),Q(-2,5),Q(1)),(Q(3,2),Q(1,7),Q(2,3))):
        g,_,c=comps(w0,x,R,sp.Integer(1)); G,_,Ric=curvature(sp.Matrix(g),[v,R,x,f],{R:R0,x:x0}); print('(a) sqrt(z)=%s R=%s: Ric=lam g:'%(w0,R0),Ric==sp.Rational(c['lam'])*G,flush=True)
def symbolic():
    K,w,x,R=field('w,x,R',QQ); g,n,c=comps(w,x,R,K(1)); on=lambda e: e.subs(R,1) if e!=0 else e; R4=range(4); A=[0,2,3]; zero=lambda e: e==0
    print('(b) on R=1: same g(K,.)',all(zero(on(g[0][b]-n[0][b])) for b in R4),'; same dK_flat',all(zero(on((g[0][b]-n[0][b]).diff(y))) for b in R4 for y in (R,x)),'; same induced metric',all(zero(on(g[a][b]-n[a][b])) for a in A for b in A))
    print('(c) det(v,phi block)=-j^2 Delta p0:',g[0][0]*g[3][3]-g[0][3]**2==-c['j']**2*c['D']*c['p0'])
    # scaling limit: coefficient of (R-1)^p in g[a][b] with p=2,1,0,0,.. ; lower coefficients vanish
    F={0:1,1:1,2:2}; ok=True
    for (a,b),p in {(0,0):2,(0,1):0,(0,3):1,(3,3):0,(2,2):0}.items():
        e,m=g[a][b],n[a][b]
        for i in range(p+1): ok&=zero(on(e-m)); e,m=e.diff(R),m.diff(R)
    print('(d) scaling limit is g_NH:',ok)
    E,z,lam,B,p0,j,D,q=[c[k] for k in ('E','z','lam','B','p0','j','D','q')]; d3=D.diff(R).diff(R).diff(R); e1=on(d3)/(6*E); eta=2*lam/E; X=g[3][3]; X0=j**2*p0/B
    print('(e) a1=-2eta/3:',e1==-2*eta/3,end=''); k1=on(c['rho2'].diff(R))/B; b1=on(X.diff(R))/X0-2*e1; print(' ; b1:',b1==4/(1+z)-2/B+4*eta/3,'; c1:',k1-b1==4/B-4/(1+z)-4*eta/3,end='')
    Om=-g[0][3]/X; A1=on(Om.diff(R)); A2=on(Om.diff(R).diff(R))/2+A1*e1/2; print(' ; A1=k0:',A1==c['k0'],'; h1:',-(X0/(j*E))*A2.diff(x)==-4*w**3*x*(1-x**2)/((3+z)*B*(1+q*x**2)))
if __name__=='__main__':
    t=time.time(); (points if sys.argv[1:]==['points'] else symbolic)(); print('%.0fs'%(time.time()-t))
