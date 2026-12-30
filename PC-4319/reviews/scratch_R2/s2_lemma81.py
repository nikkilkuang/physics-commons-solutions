"""R2, independent numerical test of Lemma 8.1.
-int <DEin_fl(eta k), d_par hhat + L_Psi g_fl> B d^3Y  =  -8 pi/B d_par k_tautau
with: random B != 1, random full affine static k, random unit direction p, NON-radial cut-off eta, random 1-form Psi singular at 0.
The linearised Einstein tensor is computed from the 4-dimensional formula with a constant metric diag(B^2,1,1,1)."""
import numpy as np, sympy as sp
rng=np.random.default_rng(3)
Y=sp.symbols('Y1:4',real=True)
def bump(t):  # C^infty, 1 for t<=1, 0 for t>=2, expression valid on 1<t<2
    return 1/(1+sp.exp(1/(2-t)-1/(t-1)))
def run(B,seed,only=None):
    rng=np.random.default_rng(seed); q=lambda:sp.Rational(int(rng.integers(-9,10)),7)
    p=rng.normal(size=3); p/=np.linalg.norm(p); p=[sp.Float(float(a),17) for a in p]
    ktt=q()+sum(q()*y for y in Y); kij=[[0]*3 for _ in range(3)]
    for i in range(3):
        for j in range(i,3): kij[i][j]=kij[j][i]=q()+sum(q()*y for y in Y)
    if only=='sp': ktt=sp.Integer(0)
    # ellipsoidal, off-centre-dependent cut-off: t = sqrt(Y^T A Y)*(1+0.1*Y1/|Y|)
    A=np.diag([1.0,1.3,0.8]); Qm,_=np.linalg.qr(rng.normal(size=(3,3))); A=Qm@A@Qm.T
    r=sp.sqrt(sum(y*y for y in Y)); t=sp.sqrt(sum(sp.Float(float(A[i,j]))*Y[i]*Y[j] for i in range(3) for j in range(3)))*(1+sp.Rational(1,10)*Y[0]/r)
    T=sp.Symbol('T'); eta=sp.Function('eta')
    g=np.array([B**2,1,1,1],float); dY=[None,*Y]
    D=lambda f,a: 0 if a==0 else sp.diff(f,dY[a])
    ek=[[0]*4 for _ in range(4)]; e_=bump(t)
    ek[0][0]=e_*ktt
    for i in range(3):
        for j in range(3): ek[i+1][j+1]=e_*kij[i][j]
    gi=[1/sp.Float(B)**2,1,1,1]; gm=[sp.Float(B)**2,1,1,1]
    tr=sum(gi[a]*ek[a][a] for a in range(4))
    lap=lambda f:sum(D(D(f,a),a) for a in range(1,4))
    div=[sum(gi[a]*D(ek[a][j],a) for a in range(4)) for j in range(4)]
    ddiv=sum(gi[a]*D(div[a],a) for a in range(4))
    DR=-lap(tr)+ddiv
    DE=[[ (-lap(ek[i][j])-D(D(tr,i),j)+D(div[j],i)+D(div[i],j))/2-(DR*gm[i]/2 if i==j else 0) for j in range(4)] for i in range(4)]
    # test tensor
    om=2/r; hh=[[0]*4 for _ in range(4)]; hh[0][0]=-sp.Float(B)**2*om
    for i in range(1,4): hh[i][i]=om
    dpar=lambda f:sum(p[i]*sp.diff(f,Y[i]) for i in range(3))
    Psi=[0]+[(sum(q()*y for y in Y)+q())/r**2+q()/r for _ in range(3)]
    Te=[[ (dpar(hh[i][j]) if hh[i][j]!=0 else 0)+D(Psi[i],j)+D(Psi[j],i) for j in range(4)] for i in range(4)]
    dens=sum(gi[i]*gi[j]*DE[i][j]*Te[i][j] for i in range(4) for j in range(4))*sp.Float(B)
    f=sp.lambdify(Y,dens,'numpy',cse=True)
    # quadrature over the shell 1<t<2; use coordinates Y=rho*w, t=rho*s(w)
    nt,ns,nq=48,28,56
    gx,gw=np.polynomial.legendre.leggauss(nt); cx,cw=np.polynomial.legendre.leggauss(nq//2); ph=2*np.pi*np.arange(nq)/nq
    C,PH=np.meshgrid(cx,ph,indexing='ij'); S=np.sqrt(1-C**2); W=np.stack([S*np.cos(PH),S*np.sin(PH),C],-1); wW=(cw[:,None]*2*np.pi/nq*np.ones_like(PH))
    sW=np.sqrt(np.einsum('abi,ij,abj->ab',W,A,W))*(1+0.1*W[...,0])
    tot=0
    for x,w in zip(gx,gw):
        tt=1.5+0.5*x; rho=tt/sW; Yp=rho[...,None]*W
        with np.errstate(all='ignore'): v=f(Yp[...,0],Yp[...,1],Yp[...,2])
        v=np.nan_to_num(v); tot+=0.5*w*np.sum(v*rho**2/sW*wW)
    lhs=-tot; rhs=float(-8*np.pi/B*(dpar(ktt) if ktt!=0 else 0))
    return lhs,rhs
for B,seed,only in((0.7,1,None),(1.6,2,None),(0.7,5,'sp'),(1.0,11,None)):
    l,r=run(B,seed,only); print(f'B={B} seed={seed} {"(k_tautau=0, spatial affine part only)" if only else ""}: lhs={l:+.10f}  predicted={r:+.10f}  diff={l-r:.1e}',flush=True)
