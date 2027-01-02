# Consistency of the right side of (6.11) with N.(1.1),(1.2):  for psi = (1/2) L_xi delta (any xi on R^3) and arbitrary w, om, T on Sigma
#  R(psi) := int_Sigma{ <T,psi> + om psi(n,n) + psi(n,grad_S w) - w (d psi).n }  equals
#  int_Sigma( om div xi - w d_n div xi )  -  int_Sigma <r1,xi^T> + int_Sigma xi^n r2 ,
#  r1 = div T - d om + A(grad w), r2 = <T,A> - Lap_S w - H om   (r1=r2=0 are the linear parts of N.(1.1),(1.2)),
#  and int_M w dd psi = int_Sigma( om div xi - w d_n div xi ) for harmonic w.  Unit sphere: n=y/|y|, A=gamma, H=2.
import sympy as sp, numpy as np, random
random.seed(11)
Y=sp.symbols('y1:4'); r=sp.sqrt(sum(t*t for t in Y)); n=[t/r for t in Y]; R=range(3)
import itertools
def rp(deg=3):
    return sum(sp.Rational(random.randint(-4,4),random.randint(1,4))*Y[0]**a[0]*Y[1]**a[1]*Y[2]**a[2] for a in itertools.product(range(deg+1),repeat=3) if sum(a)<=deg)
def hom0(f): return f.subs({Y[i]:n[i] for i in R},simultaneous=True)
Pm=[[ (1 if i==j else 0)-n[i]*n[j] for j in R] for i in R]
xi=[rp() for _ in R]; w=hom0(rp()); om=hom0(rp()); B=[[None]*3 for _ in R]
for i in R:
    for j in range(i,3): B[i][j]=B[j][i]=hom0(rp(2))
T=[[sum(Pm[i][k]*B[k][l]*Pm[l][j] for k in R for l in R) for j in R] for i in R]    # not trace free
psi=[[(xi[b].diff(Y[a])+xi[a].diff(Y[b]))/2 for b in R] for a in R]
dpsi=[sum(psi[a][b].diff(Y[a]) for a in R) for b in R]
q=sum(xi[a].diff(Y[a]) for a in R); gw=[w.diff(Y[a]) for a in R]; go=[om.diff(Y[a]) for a in R]
lhs=sum(T[a][b]*psi[a][b] for a in R for b in R)+om*sum(psi[a][b]*n[a]*n[b] for a in R for b in R)+sum(psi[a][b]*n[a]*gw[b] for a in R for b in R)-w*sum(dpsi[b]*n[b] for b in R)
rhs1=om*q-w*sum(n[a]*q.diff(Y[a]) for a in R)
divT=[sum(T[a][b].diff(Y[a]) for a in R) for b in R]
r1=[sum(Pm[b][c]*(divT[c]-go[c]+gw[c]) for c in R) for b in R]
r2=sum(T[a][a] for a in R)-sum(w.diff(Y[a],2) for a in R)-2*om
rhs2=-sum(r1[b]*xi[b] for b in R)+sum(xi[b]*n[b] for b in R)*r2
f=sp.lambdify(Y,[lhs,rhs1,rhs2],'numpy',cse=True)
mu,wm=np.polynomial.legendre.leggauss(30); ph=np.linspace(0,2*np.pi,60,endpoint=False)
ct,pp=np.meshgrid(mu,ph,indexing='ij'); st=np.sqrt(1-ct**2)
vals=f(st*np.cos(pp),st*np.sin(pp),ct); I=[float(np.sum(wm[:,None]*(2*np.pi/60)*v)) for v in vals]
print('R(psi) =',I[0],'  int(om q - w d_n q) =',I[1],'  residual terms =',I[2],'  diff =',I[0]-I[1]-I[2])
# decay and support of phi = k * zeta_1 (zeta_1 = bump of radius c0=1/4, and its e-derivative)
mu,wm=np.polynomial.legendre.leggauss(40)
rng=np.random.default_rng(1)
def chi1(c): 
    t=(c-.5)*2; return np.where(t>1e-9,np.exp(-1/np.clip(t,1e-9,None)),0.)
def k(v):
    rr=np.linalg.norm(v,axis=-1); rr=np.maximum(rr,1e-12); return chi1(v[...,2]/rr)[...,None,None]*v[...,:,None]*v[...,None,:]/rr[...,None,None]**3
g1=np.linspace(-.25,.25,41); Z=np.stack(np.meshgrid(g1,g1,g1,indexing='ij'),-1).reshape(-1,3); rz=np.linalg.norm(Z,axis=1)/.25
ze=np.where(rz<1,np.exp(-1/np.clip(1-rz**2,1e-9,None)),0.); ze/=ze.sum()
phi=lambda y: np.einsum('n,nij->ij',ze,k(y-Z))
for R_ in (4,16,64,256):
    th=np.array([.3,.2,.9]); th/=np.linalg.norm(th); h=R_*1e-2; y=R_*th
    d1=max(np.abs(phi(y+h*e)-phi(y-h*e)).max()/(2*h) for e in np.eye(3)); d2=max(np.abs(phi(y+h*e)+phi(y-h*e)-2*phi(y)).max()/h**2 for e in np.eye(3))
    print('|y-y1|=',R_,' |phi||y|=',np.abs(phi(y)).max()*R_,' |Dphi||y|^2=',d1*R_**2,' |D2phi||y|^3=',d2*R_**3)
print('phi below the cone (y_3<-c0):',np.abs(phi(np.array([.1,.1,-.3]))).max(),np.abs(phi(np.array([3.,0,1.]))).max())
