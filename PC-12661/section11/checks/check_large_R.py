"""Checks for Proposition B.6' (solutions with large R have no critical point on r=R).

1. Scaling: with u(y)=delta f(Ry)/R, g_R(y)=g(Ry), K_R(y)=R K(Ry), equation (3.5) with N=delta,
   times delta*R, is F_R(D^2u,Du,u,y)=0.  Checked at random points for random metrics g, random K, random f
   (exact derivatives by sympy, evaluation with 40 digits).
2. Scaling to a ball of radius d: u_d(z)=u(y0+dz)/d.
3. Barrier psi=(4/3) eps (1-|y|^2): F_R[psi]<0 for 1/2<=|y|<=1 for the time symmetric and a non time symmetric
   sample metric (Schwarzschild, isotropic coordinates, m=1; K = O(r^-2)), smallest R for which it holds.
4. Numbers of the proof.
"""
import random, sys, time
import sympy as sp, mpmath as mp
import numpy as np
t0=time.time(); ok=True
def report(name,cond,extra=''):
    global ok; ok&=bool(cond); print(('PASS' if cond else 'FAIL'),name,extra,flush=True)
random.seed(5)
X=sp.symbols('x1:4',real=True)
def rnd(a=-1,b=1): return sp.Rational(random.randint(int(a*1000),int(b*1000)),1000)
def rfun(scale):
    "a random smooth function of x, small"
    return scale*(rnd()*sp.sin(rnd()*X[0]+rnd()*X[1]+rnd())+rnd()*X[0]*X[2]/10+rnd()*sp.cos(rnd()*X[1]-rnd()*X[2]))
def hess(f,ginv,g):
    G=[[[sum(ginv[k,l]*(sp.diff(g[l,i],X[j])+sp.diff(g[l,j],X[i])-sp.diff(g[i,j],X[l])) for l in range(3))/2 for j in range(3)] for i in range(3)] for k in range(3)]
    return sp.Matrix(3,3,lambda i,j: sp.diff(f,X[i],X[j])-sum(G[k][i][j]*sp.diff(f,X[k]) for k in range(3)))
def lhs_rhs(f,g,K,delta,c,kappa,pt):
    """k f_11+f_22+f_33 and (C_S/delta)(kappa f-(1-k)K_11) at pt, N=delta, evaluated numerically with a frame."""
    sub=dict(zip(X,pt)); ev=lambda M: mp.matrix(np.array(M.subs(sub).evalf(40)).tolist())
    G=ev(g); Gi=G**-1
    # Christoffel symbols at the point
    dg=[ev(sp.diff(g,x)) for x in X]
    df=[mp.mpf(sp.diff(f,x).subs(sub).evalf(40)) for x in X]
    d2=[[mp.mpf(sp.diff(f,X[i],X[j]).subs(sub).evalf(40)) for j in range(3)] for i in range(3)]
    Gam=[[[sum(Gi[k,l]*(dg[j][l,i]+dg[i][l,j]-dg[l][i,j]) for l in range(3))/2 for j in range(3)] for i in range(3)] for k in range(3)]
    H=mp.matrix(3,3)
    for i in range(3):
        for j in range(3): H[i,j]=d2[i][j]-sum(Gam[k][i][j]*df[k] for k in range(3))
    KK=ev(K); F=mp.mpf(f.subs(sub).evalf(40))
    up=[sum(Gi[i,j]*df[j] for j in range(3)) for i in range(3)]
    n2=sum(up[i]*df[i] for i in range(3)); f1=mp.sqrt(n2); S=delta*f1; CS=mp.sqrt(1+S*S); k=c/(c+S*S)
    e1=[a/f1 for a in up]
    # orthonormal completion by Gram-Schmidt in g
    basis=[e1]
    for v in ([1,0,0],[0,1,0],[0,0,1]):
        w=[mp.mpf(a) for a in v]
        for e in basis:
            p=sum(G[i,j]*w[i]*e[j] for i in range(3) for j in range(3)); w=[w[i]-p*e[i] for i in range(3)]
        n=mp.sqrt(sum(G[i,j]*w[i]*w[j] for i in range(3) for j in range(3)))
        if n>mp.mpf('1e-3') and len(basis)<3: basis.append([a/n for a in w])
    q=lambda M,e: sum(M[i,j]*e[i]*e[j] for i in range(3) for j in range(3))
    L=k*q(H,basis[0])+q(H,basis[1])+q(H,basis[2])
    r=CS/delta*(kappa*F-(1-k)*q(KK,basis[0]))
    return L,r
def F_R(u,g,K,delta,c,kR2,pt,d=1):
    """a^{ij}(D_ij u-d Gam^k_ij D_k u)-d C_S(kR2*d*u/delta-K(Du,Du)/(c+|Du|^2)), at pt (coordinates of u)."""
    sub=dict(zip(X,pt)); ev=lambda M: mp.matrix(np.array(M.subs(sub).evalf(40)).tolist())
    G=ev(g); Gi=G**-1; dg=[ev(sp.diff(g,x)) for x in X]
    du=[mp.mpf(sp.diff(u,x).subs(sub).evalf(40)) for x in X]
    d2=[[mp.mpf(sp.diff(u,X[i],X[j]).subs(sub).evalf(40)) for j in range(3)] for i in range(3)]
    Gam=[[[sum(Gi[k,l]*(dg[j][l,i]+dg[i][l,j]-dg[l][i,j]) for l in range(3))/2 for j in range(3)] for i in range(3)] for k in range(3)]
    up=[sum(Gi[i,j]*du[j] for j in range(3)) for i in range(3)]; n2=sum(up[i]*du[i] for i in range(3))
    KK=ev(K); U=mp.mpf(u.subs(sub).evalf(40)); CS=mp.sqrt(1+n2)
    a=lambda i,j: Gi[i,j]-up[i]*up[j]/(c+n2)
    return (sum(a(i,j)*(d2[i][j]-sum(Gam[k][i][j]*du[k] for k in range(3))) for i in range(3) for j in range(3))
            -CS*(d*kR2*d*U/delta-d*sum(KK[i,j]*up[i]*up[j] for i in range(3) for j in range(3))/(c+n2)))
mp.mp.dps=40
worst=0; worst2=0
for case in range(6):
    f=2+rfun(1); g=sp.eye(3)+sp.Matrix(3,3,lambda i,j:0); h=sp.zeros(3,3); K=sp.zeros(3,3)
    for i in range(3):
        for j in range(i,3):
            a=(rnd()*sp.sin(rnd()*X[0]+rnd()*X[1]+rnd())+rnd()*sp.cos(rnd()*X[1]-rnd()*X[2]))/8; h[i,j]=a; h[j,i]=a   # |h_ij|<=1/4: g>0
            b=rfun(1); K[i,j]=b; K[j,i]=b
    g=g+h
    R=sp.Integer(random.randint(3,30)); delta=mp.mpf(random.randint(1,9))/10; c=1+mp.mpf(random.randint(0,100))/1000; kappa=mp.mpf(random.randint(0,100))/1000
    y=[rnd() for _ in range(3)]; sc={X[i]:R*X[i] for i in range(3)}
    L,r=lhs_rhs(f,g,K,delta,c,kappa,[R*a for a in y])
    dl=sp.Float(str(delta),40)
    u=dl*f.subs(sc,simultaneous=True)/R; gR=g.subs(sc,simultaneous=True); KR=R*K.subs(sc,simultaneous=True)
    v=F_R(u,gR,KR,delta,c,kappa*mp.mpf(int(R))**2,y)
    e=abs(v-delta*mp.mpf(int(R))*(L-r))/(1+abs(L)+abs(r)); worst=max(worst,e)
    # ball of radius d around y0
    d=sp.Rational(random.randint(5,90),1000); y0=[rnd() for _ in range(3)]; z=[rnd()/2 for _ in range(3)]
    sh={X[i]:y0[i]+d*X[i] for i in range(3)}
    ud=u.subs(sh,simultaneous=True)/d; gd=gR.subs(sh,simultaneous=True)
    # Christoffel symbols of g_R(y0+dz) as a function of z are d*Gam: so F with the z-metric, K-term and u-term times d
    v2=F_R(ud,gd,KR.subs(sh,simultaneous=True),delta,c,kappa*mp.mpf(int(R))**2,z,d=mp.mpf(d.p)/d.q)
    v1=F_R(u,gR,KR,delta,c,kappa*mp.mpf(int(R))**2,[y0[i]+d*z[i] for i in range(3)])
    worst2=max(worst2,abs(v2-mp.mpf(d.p)/d.q*v1)/(1+abs(v1)))
report('1. (3.5) with N=delta, times delta*R, equals F_R[u] (6 random cases)',worst<mp.mpf('1e-30'),'max rel. error %s'%mp.nstr(worst,3))
report('2. ball of radius d: F_d[u_d] = d*F_R[u] (6 random cases)',worst2<mp.mpf('1e-30'),'max rel. error %s'%mp.nstr(worst2,3))
# 3. barrier, vectorized double precision: conformally flat metric g=phi^4 delta, phi=1+m/2r
def barrier(R,delta,T,c,m,kap2,k0,n=4000,seed=1):
    rng=np.random.default_rng(seed); eps=delta*T/R; s=rng.uniform(.5,1,n); s[:2]=[.5,1]; v=rng.normal(size=(n,3)); v/=np.linalg.norm(v,axis=1)[:,None]; y=v*s[:,None]
    r=R*s; phi=1+m/(2*r); p4=phi**4; dlog=(-2*m/r**2/phi*R)[:,None]*v     # d_y log(phi^4)/2 = 2 dphi/phi
    D=-8/3*eps*y; U=4/3*eps*(1-s**2); up=D/p4[:,None]; n2=(up*D).sum(1)
    # Hessian of psi for g_R=p4*delta: D_ij u-(dl_i D_j+dl_j D_i-delta_ij dl.D), dl=dlog
    dd=(dlog*D).sum(1)
    # trace with a^{ij}=delta/p4-up up/(c+n2)
    tr=(-8*eps-(2*dd-3*dd))/p4
    q=(-8/3*eps*(up**2).sum(1)-(2*(dlog*up).sum(1)*(D*up).sum(1)-(up**2).sum(1)*dd))/(c+n2)
    Kq=k0*R*r**-2.*np.abs(up**2).sum(1)*p4      # |K|<=k0 r^-2, worst sign
    return (tr-q-np.sqrt(1+n2)*(kap2*U/delta)+np.sqrt(1+n2)*Kq/(c+n2)).max()/eps
out=[(R,barrier(R,.5,3.,1.05,1.,1.,5.)) for R in (3,5,10,30,100,1000,1e4)]
print('   max F_R[psi]/eps for R =',', '.join('%g: %.3f'%o for o in out))
report('3. F_R[psi] <= -(4/3) eps for R>=30 (m=1, |K|<=5/r^2, delta=1/2, T=3)',all(v<=-4/3 for R,v in out if R>=30))
lim=barrier(1e7,.5,3.,1.05,1.,0.,5.); report('   limit R->infinity is -(4/3)*6 = -8',abs(lim+8)<1e-3,'%.5f'%lim)
# 4. numbers
r=sp.Rational; Rp=r(2,5)
report('4a. barrier at |y|=1/2: (4/3)(1-1/4)=1',r(4,3)*(1-r(1,4))==1)
report('4b. d=(1-|y0|)/4, |y0|>=5/8: ball in |y|>=17/32>1/2; 1-|y|<=5d there; bound (8/3)*5=40/3',r(5,8)-r(3,8)/4==r(17,32) and r(8,3)*5==r(40,3))
report('4c. 0.3<=|y0|<=5/8: ball of radius 1/20 lies in 1/4<=|y|<1',r(3,10)-r(1,20)>=r(1,4) and r(5,8)+r(1,20)<1)
report('4d. (B2.2) with R\'=2/5 at |Y|=1: 16/21 < 1',4*Rp**2/(1-Rp**2)==r(16,21) and r(16,21)<1,'= %.4f'%float(r(16,21)))
print('ALL PASS' if ok else 'SOME FAILED','(%.0f s)'%(time.time()-t0))
