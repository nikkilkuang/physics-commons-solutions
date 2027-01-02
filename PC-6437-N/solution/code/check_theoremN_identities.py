# numerical check of the boundary identities used in drafts/theoremN.md (Lemma 5 (b), (d) and 4.1) on an ellipsoid-like surface
# all integrals: Gauss-Legendre in cos(theta), trapezoid in phi; derivatives by sympy
import sympy as sp, numpy as np
t,p=sp.symbols('t p',real=True); X,Y,Z_=sp.symbols('X Y Z',real=True); R3=[X,Y,Z_]
# surface: x = (a sin t cos p, b sin t sin p, c cos t)*(1+small)
rad=1+sp.Rational(1,10)*sp.sin(t)**2*sp.cos(2*p)+sp.Rational(1,12)*sp.cos(t)
F=sp.Matrix([sp.Rational(6,5)*sp.sin(t)*sp.cos(p),sp.sin(t)*sp.sin(p),sp.Rational(9,10)*sp.cos(t)])*rad
y=[t,p]
E=[F.diff(v) for v in y]
g=sp.Matrix(2,2,lambda i,j:E[i].dot(E[j])); 
cr=E[0].cross(E[1])
n_un=cr   # outward for (theta,phi)
import itertools
# numeric approach: evaluate all needed derivatives by lambdify on a grid
def lam(e): return sp.lambdify((t,p),e,'numpy')
Nn,Np=48,96
xg,wg=np.polynomial.legendre.leggauss(Nn); th=np.arccos(xg); ph=2*np.pi*np.arange(Np)/Np
TH,PH=np.meshgrid(th,ph,indexing='ij'); W=np.outer(wg/np.sin(th),np.ones(Np)*2*np.pi/Np)   # dt dp weights
def ev(e):
    r=lam(e)(TH,PH); return np.broadcast_to(np.asarray(r,float),TH.shape).copy()
f=np.array([ev(c) for c in F]); e=np.array([[ev(c) for c in E[i]] for i in range(2)])         # e[i][a]
dd=np.array([[[ev(c) for c in F.diff(y[i]).diff(y[j])] for j in range(2)] for i in range(2)])  # dd[i][j][a]
G=np.einsum('iaxy,jaxy->ijxy',e,e); det=G[0,0]*G[1,1]-G[0,1]**2; sq=np.sqrt(det)
Gi=np.array([[G[1,1],-G[0,1]],[-G[0,1],G[0,0]]])/det
n=np.cross(e[0],e[1],axis=0)/sq
A=-np.einsum('ijaxy,axy->ijxy',dd,n)          # A(X,Y)=<D_X n,Y> = -<F_ij,n>
H=np.einsum('ijxy,ijxy->xy',Gi,A)
Gam=np.einsum('klxy,ijaxy,laxy->kijxy',Gi,dd,e)
I=lambda q: float(np.sum(q*sq*W))
# ambient functions -> restrict to the surface
def amb(ex):
    fn=sp.lambdify(R3,ex,'numpy'); r=fn(f[0],f[1],f[2]); return np.broadcast_to(np.asarray(r,float),TH.shape).copy()
def grad_amb(ex): return np.array([amb(sp.diff(ex,c)) for c in R3])
def hess_amb(ex): return np.array([[amb(sp.diff(ex,c,d)) for d in R3] for c in R3])
# surface function = restriction of an ambient polynomial: gradient, Laplacian
def sgrad(ex):  # tangential gradient vector in R^3
    D=grad_amb(ex); return D-n*np.einsum('axy,axy->xy',D,n)
def slap(ex):   # Lap_S f = tr_T D^2 f - H D_n f
    D=grad_amb(ex); HH=hess_amb(ex)
    return np.einsum('aaxy->xy',HH)-np.einsum('abxy,axy,bxy->xy',HH,n,n)-H*np.einsum('axy,axy->xy',D,n)
# A as a bilinear form on ambient tangent vectors: A_ab
up=np.einsum('ijxy,jaxy->iaxy',Gi,e)      # dual basis vectors
Aab=np.einsum('ijxy,iaxy,jbxy->abxy',A,up,up)
# trace-free tangential tensor T = tangential projection of an ambient symmetric tensor field, made trace free
def Tfield(Q):
    q=np.array([[amb(Q[a][b]) for b in range(3)] for a in range(3)])
    Pi=np.eye(3)[:,:,None,None]-np.einsum('axy,bxy->abxy',n,n)
    TT=np.einsum('acxy,cdxy,dbxy->abxy',Pi,q,Pi); tr=np.einsum('aaxy->xy',TT); return TT-0.5*tr*Pi
# <div T, xi^T> is computed weakly: -int <T, grad xi^T> = -int <T, (D xi)^T> + int xi^n <T,A>
rng=np.random.default_rng(1)
def poly(deg,k=6):
    ex=0
    for _ in range(k):
        a=rng.integers(0,deg+1,3); ex+=sp.Rational(int(rng.integers(-9,10)),10)*X**int(a[0])*Y**int(a[1])*Z_**int(a[2])
    return ex
v,pp=poly(2),poly(2); Q=[[0]*3 for _ in range(3)]
for a in range(3):
    for b in range(a,3): Q[a][b]=Q[b][a]=poly(2,4)
T=Tfield(Q); vg=sgrad(v); vl=slap(v); P=amb(pp); dP=sgrad(pp)
ip=lambda a,b: np.einsum('axy,axy->xy',a,b)
TA=np.einsum('abxy,abxy->xy',T,Aab)
# ---- (d): Z harmonic, divergence free polynomial field
def harm_divfree():
    # Z = curl(curl(h c)) + curl(h2 c2) with harmonic h: harmonic and divergence free
    h=sp.Rational(3,10)*(X**3*Y-X*Y**3)+sp.Rational(1,2)*(X**2-Z_**2)*Y*0+sp.Rational(2,5)*(X**2*Z_-Y**2*Z_)+X*Y*Z_+sp.Rational(1,5)*(2*Z_**3-3*Z_*X**2-3*Z_*Y**2)
    h2=sp.Rational(7,10)*(X**2-Y**2)+sp.Rational(3,10)*X*Z_+sp.Rational(1,3)*(Y**3-3*Y*X**2)
    def curl(w): return [sp.diff(w[2],Y)-sp.diff(w[1],Z_),sp.diff(w[0],Z_)-sp.diff(w[2],X),sp.diff(w[1],X)-sp.diff(w[0],Y)]
    c1=[1,2,-1]; c2=[sp.Rational(1,2),-1,3]
    a=curl(curl([h*c for c in c1])); b=curl([h2*c for c in c2])
    return [sp.expand(a[i]+b[i]) for i in range(3)]
Zf=harm_divfree()
print('Z: div, Lap =',sp.simplify(sum(sp.diff(Zf[i],R3[i]) for i in range(3))),[sp.simplify(sum(sp.diff(z,c,2) for c in R3)) for z in Zf])
def field(xi):
    x=np.array([amb(q) for q in xi]); D=np.array([[amb(sp.diff(xi[b],R3[a])) for b in range(3)] for a in range(3)])  # D[a][b]=d_a xi_b
    return x,D
def divT(xi):   # <div T, xi^T>
    x,D=field(xi); return -I(np.einsum('abxy,abxy->xy',T,D))+I(ip(x,n)*TA)
x,D=field(Zf); h=D+np.swapaxes(D,0,1); zn=ip(x,n)
lhs=-I(np.einsum('abxy,axy,bxy->xy',h,vg,n)+P*np.einsum('abxy,axy,bxy->xy',h,n,n)+np.einsum('abxy,abxy->xy',T,h))
rhs=2*(divT(Zf)-I(ip(dP,x))+I(np.einsum('abxy,axy,bxy->xy',Aab,vg,x)))+2*I(zn*(vl+H*P-TA))
print('(d):  -int{h(dv,n)+p h(n,n)+<T,h>} =',lhs,'  2<divT-dp+A dv,Z>+2 int Z^n(Lap v+Hp-<T,A>) =',rhs)
# ---- (b): boundary part of the identity, arbitrary xi
xi=[poly(3),poly(3),poly(3)]; x,D=field(xi); xn=ip(x,n)
cu=lambda w:[sp.diff(w[2],Y)-sp.diff(w[1],Z_),sp.diff(w[0],Z_)-sp.diff(w[2],X),sp.diff(w[1],X)-sp.diff(w[0],Y)]
cc=cu(cu(xi)); divx=amb(sum(sp.diff(xi[i],R3[i]) for i in range(3)))
h=(D+np.swapaxes(D,0,1))/2
lhs=I(P*divx)-0.5*I(amb(v)*ip(np.array([amb(c) for c in cc]),n))-I(np.einsum('abxy,axy,bxy->xy',h,vg,n)+P*np.einsum('abxy,axy,bxy->xy',h,n,n)+np.einsum('abxy,abxy->xy',T,h))
rhs=(divT(xi)-I(ip(dP,x))+I(np.einsum('abxy,axy,bxy->xy',Aab,vg,x)))+I(xn*(vl+H*P-TA))
print('(b): ',lhs,rhs)
# ---- 4.1: int{ <div T - dq + A du, F> + F^n (Lap u + H q - <T,A>) } = 2 int q   (T = uS, q = u_nu)
xi=[X,Y,Z_]; x,D=field(xi); xn=ip(x,n)
print('4.1:',(divT(xi)-I(ip(dP,x))+I(np.einsum('abxy,axy,bxy->xy',Aab,vg,x)))+I(xn*(vl+H*P-TA)),2*I(P))
