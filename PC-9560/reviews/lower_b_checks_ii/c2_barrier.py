"""c2: the Hopf barrier of Claim 1 in Section 4.5.
Part 1 (algebra):  beta = exp(-a t^2) - exp(-16 a R^2).  With a >= max(16/rho^2, 2 sqrt(C)/rho, 4C/rho) one has, for all t >= rho/2,
    Lap beta - C (beta + |D beta|) >= a^2 t^2 exp(-a t^2)     (this explicit choice is mine; the text only says "alpha large").
Part 2 (geometry): collars dd^2 + gamma_d over a flat plane with H_0 = 0 (the limit n -> infinity), gamma_d = exact solution of the Riccati
equation for a random x-dependent curvature term, |Rm|, |D Rm| of size Lambda.  div n of the upward normal field of the translated graphs is
computed from the exact formula verified in c1 at random points of ALL of V = {rho/2 < t < 4R, 0 <= d < v(x)}; its sign must be negative,
in particular at heights far below v.  Also: how small eps has to be, and that the claim fails for the 'wrong' barrier exp(-a t^2) with small a.
All quantities are divided by exp(-a t^2) in order to avoid underflow; mpmath with 60 digits is used in Part 2.
"""
import numpy as np, mpmath as mp, sys
mp.mp.dps=60
rng=np.random.default_rng(5); ok=True
print('Part 1: min over t>=rho/2 of [ (4a^2t^2-4a-C-2Cat) - a^2t^2 ]  (must be >= 0)')
for C in (0.5,3,20,200):
    for rho in (1,0.3,0.05):
        a=max(16/rho**2,2*np.sqrt(C)/rho,4*C/rho)
        t=np.concatenate([np.linspace(rho/2,10*rho,4001),np.geomspace(rho/2,1e4,4001)])
        m=(3*a*a*t*t-4*a-C-2*C*a*t).min(); ok&=(m>=-1e-9*a)
        print(f'  C={C:6} rho={rho:5}: alpha={a:10.1f}  min={m:12.3f}  {"ok" if m>=-1e-9*a else "FAIL"}')
# ------------------------------------------------------------------ Part 2
# collar metric: gamma_d = (1 + d A + d^2 B)^2-type is awkward; use gamma_d = delta + 2 d A0(x) + d^2 Q(x) with trace-free A0, all smooth & bounded.
# This is an exact metric; its curvature is bounded for d <= d_0; H_d = O(d), sign of H_d arbitrary (we take it POSITIVE: worst case).
class Collar:
    def __init__(s,Lam,seed):
        r=np.random.default_rng(seed); s.L=Lam
        s.k=[(r.normal(size=2),r.uniform(0,6.28),r.normal()) for _ in range(4)]
        s.sq=np.sqrt(Lam)
    def f(s,j,x):           # bounded smooth functions with derivatives
        (w,p,c)=s.k[j]; th=mp.mpf(w[0])*x[0]+mp.mpf(w[1])*x[1]+p
        return mp.sin(th),[mp.cos(th)*mp.mpf(w[0]),mp.cos(th)*mp.mpf(w[1])]
    def data(s,x,d):
        a,da=s.f(0,x); b,db=s.f(1,x); e,de=s.f(2,x)
        q=s.sq/2
        A0=[[q*a,q*b],[q*b,-q*a]]; dA0=[[[q*da[m],q*db[m]],[q*db[m],-q*da[m]]] for m in range(2)]
        # Q = Lam*( (1+e/2) * 1 ) : pushes H_d up:  H_d ~ d*(tr Q - |A0|^2*2..) > 0
        Q=[[s.L*(1+e/2)*2,0],[0,s.L*(1+e/2)*2]]; dQ=[[[s.L*de[m],0],[0,s.L*de[m]]] for m in range(2)]
        I=[[1,0],[0,1]]
        g=mp.matrix(2,2); A=mp.matrix(2,2); dg=[mp.matrix(2,2),mp.matrix(2,2)]
        for i in range(2):
            for j in range(2):
                g[i,j]=I[i][j]+2*d*A0[i][j]+d*d*Q[i][j]; A[i,j]=A0[i][j]+d*Q[i][j]
                for m in range(2): dg[m][i,j]=2*d*dA0[m][i][j]+d*d*dQ[m][i][j]
        return g,A,dg
def WHv(col,x,d,Dv,D2v):
    """W*div n at the point (x,d) for the translated graph through it (exact formula (M) of c1)"""
    g,A,dg=col.data(x,d); gi=g**-1
    H=sum(gi[i,j]*A[i,j] for i in range(2) for j in range(2))
    up=[sum(gi[i,j]*Dv[j] for j in range(2)) for i in range(2)]
    Gam=lambda k,i,j: sum(gi[k,l]*(dg[i][l,j]+dg[j][l,i]-dg[l][i,j]) for l in range(2))/2
    Hs=mp.matrix(2,2)
    for i in range(2):
        for j in range(2): Hs[i,j]=D2v[i][j]-sum(Gam(k,i,j)*Dv[k] for k in range(2))
    lap=sum(gi[i,j]*Hs[i,j] for i in range(2) for j in range(2)); W2=1+sum(up[i]*Dv[i] for i in range(2))
    return -lap+H+sum((A[i,j]+Hs[i,j])*up[i]*up[j] for i in range(2) for j in range(2))/W2
def test(Lam,rho,R,a,eps,N,seed):
    col=Collar(Lam,seed); worst=-mp.inf; x0=[mp.mpf(rng.uniform(-R,R))/2,mp.mpf(rng.uniform(-R,R))/2]
    for _ in range(N):
        t=mp.mpf(rng.uniform(rho/2,4*R)) if rng.random()<.7 else mp.mpf(4*R)-mp.mpf(10)**(-rng.uniform(0,20)); ph=rng.uniform(0,2*np.pi)
        if t<=rho/2: continue
        e=mp.e**(-a*t*t); E=mp.e**(-16*a*R*R); v=eps*(e-E); c,s=mp.cos(ph),mp.sin(ph); X=[t*c,t*s]
        x=[x0[0]+X[0],x0[1]+X[1]]
        Dv=[-2*a*eps*e*X[i] for i in range(2)]
        D2v=[[eps*e*(4*a*a*X[i]*X[j]-(2*a if i==j else 0)) for j in range(2)] for i in range(2)]
        u=rng.random(); d=v*(mp.mpf(u) if u<.8 else (0 if u<.9 else mp.mpf(10)**(-rng.uniform(0,30))))
        val=WHv(col,x,d,Dv,D2v)/(eps*e*a*a*t*t); worst=max(worst,val)
    return worst
print('Part 2: max over V of  W div n / (eps a^2 t^2 exp(-a t^2))   (must be < 0)')
for Lam,rho,R in ((1,1,1),(1,0.5,2),(9,0.4,1),(100,0.2,1)):
    C=6*max(1,np.sqrt(Lam),Lam)       # generous constant for this family
    a=max(16/rho**2,2*np.sqrt(C)/rho,4*C/rho)
    for eps in (mp.mpf(1)/(100*a*C),):
        w=max(test(Lam,rho,R,a,eps,1200,sd) for sd in range(3)); ok&=(w<0)
        print(f'  Lam={Lam:4} rho={rho} R={R}: alpha={a:8.1f} eps={mp.nstr(eps,3)}  max={mp.nstr(w,6)}  {"ok" if w<0 else "FAIL"}')
w=test(9,0.4,1,4.0,mp.mpf(1)/1000,1200,0); print('  control (alpha too small, 4.0; Lam=9, rho=0.4): max =',mp.nstr(w,4),'(positive, i.e. alpha large IS needed)'); ok&=(w>0)
# n finite: H_0 = h>0 (o(1) term). The sign survives iff h << eps*c_1; c_1 = min a^2t^2 exp(-a t^2) on [rho/2,4R]
rho,R,Lam=1,1,1; C=6; a=max(16/rho**2,2*np.sqrt(C)/rho,4*C/rho); c1=min((a*rho/2)**2*np.exp(-a*rho**2/4),(4*a*R)**2*np.exp(-16*a*R*R))
print(f'  size of c_1 for (rho,R,Lam)=(1,1,1): alpha={a}, c_1={c1:.2e}:  n_1 is finite but huge; harmless, because n is chosen last')
print('ALL PASS' if ok else 'FAILURE'); sys.exit(0 if ok else 1)
