"""o3: upper bound in Corollary 4.2(1): the exteriors X_{r,eps} of Theorem 2.1 lie in A_r(c) for small r.  Explicit rotationally symmetric example with K != 0:
near p: g = constant sectional curvature k0, K = lam*g (lam const), so 16 pi mu = 6 k0 + 6 lam^2, J = 0 (k0 < 0 allowed).  The construction of Steps 1 and 3 of Section 2 is carried out in closed form
(only int zeta_eps t^2 dt by quadrature); then R of the exterior, mu, J are computed with the EXACT radial formulas, and R_original = R_rescaled/r^2 is compared for r -> 0.
Also: R >= -(2/3)(tr K)^2 and |tr K|_original bounded, i.e. membership follows already from the first bullet of 4.1."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[k]='1'
import numpy as np, sympy as sp
ok=True
def chk(n,c,e=''):
    global ok; ok&=bool(c); print(f'  {n:104s} {str(e):>22s} {"ok" if c else "FAIL"}')
x=sp.symbols('x'); st=1/(1+sp.exp(1/x-1/(1-x))); D=[sp.lambdify(x,sp.diff(st,x,j),'numpy') for j in range(4)]
def step(v,j):
    out=np.where(v>=1,1.0 if j==0 else 0.0,0.0); m=(v>0.02)&(v<0.98)
    with np.errstate(all='ignore'): out[m]=D[j](v[m])
    if j==0: out[(v>=0.98)]=1.0
    return out
def cut(s,a,b): return [ (1.0 if j==0 else 0.0)-step((s-a)/(b-a),j)/(b-a)**j for j in range(4)]
def run(k0,lam,eps,r,s):
    a=(6*k0+6*lam**2)/(16*np.pi)
    Z=cut(s,1.1,1.5); Ze=cut(s,1+eps/4,1+eps)
    # p = -zeta k0 s^3/6 (F = s+p linearly), derivatives
    P0=[-k0*s**3/6,-k0*s**2/2,-k0*s,-k0*np.ones_like(s)]
    p=Z[0]*P0[0]; p1=Z[1]*P0[0]+Z[0]*P0[1]; p2=Z[2]*P0[0]+2*Z[1]*P0[1]+Z[0]*P0[2]
    eta=a*Ze[0]+eps*s**-3.5
    fz=Ze[0]*s**2; I=np.concatenate([[0],np.cumsum((fz[1:]+fz[:-1])/2*np.diff(s))])
    w=lam**2+8*np.pi*(a*I+eps*2*(1-s**-0.5))+2*(s*p1-(-k0/2)); w1=8*np.pi*eta*s**2+2*(p1+s*p2)
    u=w/s; u1=(w1-u)/s
    q=[lam*s**2/2,lam*s,lam*np.ones_like(s)]
    f1=Z[1]*q[0]+Z[0]*q[1]; f2=Z[2]*q[0]+2*Z[1]*q[1]+Z[0]*q[2]
    z=np.sqrt(complex(k0))*r; Fr2=((np.sin(z)/z)**2).real; Hr=(2*z/np.tan(z)).real
    b=Hr*Fr2-2+4*k0*r**2/3
    G=s**2*(1-r**2*Z[0]*k0*s**2/3)+Z[0]*((Fr2-(1-k0*r**2/3))+(s-1)*b)                       # F^2
    A0=(Fr2-(1-k0*r**2/3)); L=A0+(s-1)*b
    G1=2*s-r**2*k0/3*(Z[1]*s**4+4*Z[0]*s**3)+Z[1]*L+Z[0]*b
    G2=2-r**2*k0/3*(Z[2]*s**4+8*Z[1]*s**3+12*Z[0]*s**2)+Z[2]*L+2*Z[1]*b
    N2=1+r**2*(u-f1**2); N=np.sqrt(N2); N1=r**2*(u1-2*f1*f2)/(2*N)
    F=np.sqrt(G); F1=G1/(2*F); F2=(G2-2*F1**2)/(2*F)
    R=2/G*(1-(F1/N)**2)-4/F/N*(F2/N-F1*N1/N2)
    lr=2*r*lam-2*r*lam/Fr2
    A=r*f2/N2; Bn=r*s*f1+Z[0]*0.5*lr*Fr2; B=Bn/G; tr=A+2*B; K2=A**2+2*B**2
    B1=np.gradient(B,s,edge_order=2)
    mu=(R+tr**2-K2)/(16*np.pi); J=(2*F1/F*(A-B)-2*B1)/N/(8*np.pi)
    H0=2*F1[0]/(N[0]*F[0])
    return R/r**2,tr/r,mu/r**2,J/r**2,(F[0]**2-Fr2,H0-Hr,2*B[0]-2*r*lam),eta
s=np.concatenate([np.linspace(1,1.6,240001),np.geomspace(1.6,1e4,20001)[1:]])
for k0,lam,eps in ((0.7,0.4,0.2),(-0.5,0.9,0.1),(1e-6,1.3,0.24)):
    print(f'k0={k0}, lam={lam}, eps={eps}'); Rm=[];Tm=[]
    for r in (0.1,0.03,0.01,0.003,0.001,0.0001):
        Ro,To,mu,J,bd,eta=run(k0,lam,eps,r,s); Rm.append((Ro.min(),Ro.max())); Tm.append(abs(To).max())
        if r==0.0001: m=s<=100; err=abs(mu-eta)[m].max(); mj=((mu-abs(J))/eta)[m].min(); bdm=max(map(abs,bd))      # J/r^2 = O(r) with a large constant (derivatives of the cutoffs), so r has to be small
    print('    min, max of R in original units for r=.1,.03,.01,.003,.001,.0001:',[f'{a:.3f},{b:.3f}' for a,b in Rm]); print('    max|tr K| in original units:',[f'{t:.3f}' for t in Tm])
    chk('boundary data (gamma,H,P) exact at r=0.0001',bdm<1e-9,f'{bdm:.1e}')
    chk('mu/r^2 = eta_eps + O(r) and (mu-|J|)/(r^2 eta_eps) > 0 on [1,100] at r=0.0001',err<0.01 and mj>0,f'{err:.2e}, {mj:.1e}')
    chk('R (original units) bounded as r -> 0: last two values agree to 5%',abs(Rm[-1][0]-Rm[-2][0])<=0.05*(1+abs(Rm[-1][0])),f'{Rm[-1][0]:.4f}')
    chk('hence R >= -c^2 r^-6 for c = 1 and c = r (r^-3 c -> infinity) at r = 0.001',Rm[-1][0]>=-1e-6*(1e-3)**-6 and Rm[-1][0]>=-1e18)
    chk('R >= -(2/3)(tr K)^2 pointwise at r=0.001',(run(k0,lam,eps,1e-3,s)[0]+2/3*run(k0,lam,eps,1e-3,s)[1]**2).min()>-1e-6)
print('ALL PASS' if ok else 'FAILURE')
# size of J: (mu-|J|)/(r^2 eta_eps) on [1,100] for several r; |J|/r^2 should be O(r) (halving behaviour), so a negative value at larger r only means r > r_eps
for k0,lam,eps in ((0.7,0.4,0.2),(-0.5,0.9,0.1),(1e-6,1.3,0.24)):
    m=s<=100; row=[]
    for r in (1e-2,1e-3,1e-4):
        Ro,To,mu,J,bd,eta=run(k0,lam,eps,r,s); row.append((float(((mu-abs(J))/eta)[m].min()),float(abs(J)[m].max()/r)))
    print(f'k0={k0:g}, lam={lam}: min (mu-|J|)/(r^2 eta) and max |J|/r^3 for r=1e-2,1e-3,1e-4:',[f'{a:.3f}, {b:.2f}' for a,b in row])
