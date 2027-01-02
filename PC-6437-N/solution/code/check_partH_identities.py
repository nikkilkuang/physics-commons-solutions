# Checks for Part H (reflection-symmetric exteriors).
# (A) pointwise identities of Lemma H2: div X = (1/2) u |S|^2 e^n, div Y = (1/2)|S|^2 e^n - <d log u, Y>  (random jets that satisfy N.(1.1), N.(1.2))
# (B) the Gauss-Bonnet identity behind (1.1) on the plane z = 0 of reflection-symmetric static vacuum metrics (Weyl form):
#     int_T |d log u|^2 dA = 2 pi (chi(T) - 1) + int_c ( A(t,t) + omega/u ) ds ,  T = {z = 0, r >= r0}, chi(T) = 0
#     for the Schwarzschild, the Curzon and the symmetric two-particle (Curzon-Chazy) solution
# (C) sign check: for two particles the metric on T closes up at r = 0 with a cone angle > 2 pi (strut), and
#     int_T |d log u|^2 = 2 pi (beta - 1) for the cone angle 2 pi beta
import sympy as sp, numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(5)
# ---------- (A)
worst=0.0
for _ in range(200):
    A=rng.normal(size=(2,2)); A=(A+A.T)/2; H=np.trace(A)
    a,b=rng.normal(size=2); S=np.array([[a,b],[b,-a]])
    u=abs(rng.normal())+0.3; du=rng.normal(size=2); om=rng.normal()
    dS=np.zeros((2,2,2)); # dS[i,j,k] = d_k S_ij, trace free
    for k in range(2):
        p,q=rng.normal(size=2); dS[:,:,k]=[[p,q],[q,-p]]
    eT=rng.normal(size=2); en=rng.normal()
    KK=0.5*np.sum(S*S)+np.sum(S*A)
    lap=u*KK-H*om                                   # N.(1.2)
    divuS=np.array([u*sum(dS[i,j,j] for j in range(2))+S[i]@du for i in range(2)])
    dom=divuS+A@du                                  # N.(1.1): div(uS) = d omega - A(du,.)
    deT=-en*A                                       # nabla_k e^T_i
    den=A@eT
    # div X, X = u S(e^T) - om e^T + e^n du
    divX=divuS@eT+u*np.sum(S*deT)-dom@eT-om*np.trace(deT)+den@du+en*lap
    r1=divX-0.5*u*np.sum(S*S)*en
    X=u*S@eT-om*eT+en*du; Y=X/u
    divY=divX/u-X@du/u**2
    r2=divY-(0.5*np.sum(S*S)*en-(du/u)@Y)
    worst=max(worst,abs(r1),abs(r2))
print('A  largest error of div X, div Y over 200 random jets: %.2e'%worst); assert worst<1e-11
# ---------- (B): Weyl metrics  g = e^{-2U}( e^{2k}(dr^2+dz^2) + r^2 dphi^2 ), u = e^U.  On T = {z=0} (totally geodesic by symmetry)
def report(name,U,k,r0):
    r,z=sp.symbols('r z',positive=True)
    Ue=U(r,z); ke=k(r,z)
    # field equations: U harmonic, k_r = r(U_r^2-U_z^2), k_z = 2 r U_r U_z  (checked numerically at a few points)
    e1=sp.diff(Ue,r,2)+sp.diff(Ue,r)/r+sp.diff(Ue,z,2); e2=sp.diff(ke,r)-r*(sp.diff(Ue,r)**2-sp.diff(Ue,z)**2); e3=sp.diff(ke,z)-2*r*sp.diff(Ue,r)*sp.diff(Ue,z)
    f=sp.lambdify((r,z),[e1,e2,e3],'mpmath')
    m=max(abs(complex(x)) for p in [(0.7,0.4),(1.3,2.1),(2.2,0.3)] for x in f(*p)); assert m<1e-9,(name,m)
    U0=sp.simplify(Ue.subs(z,0)) if name!='two' else Ue.subs(z,0); k0=ke.subs(z,0)
    Ur=sp.lambdify(r,sp.diff(U0,r),'numpy'); Uf=sp.lambdify(r,U0,'numpy'); kf=sp.lambdify(r,k0,'numpy')
    # dA = e^{-2U+k} r dr dphi, |dU|^2 = e^{2U-2k} U_r^2
    I=2*np.pi*(quad(lambda s: np.exp(-kf(s))*s*Ur(s)**2,r0,10*r0,limit=200,epsabs=1e-12)[0]+quad(lambda s: np.exp(-kf(s))*s*Ur(s)**2,10*r0,np.inf,limit=200,epsabs=1e-12)[0])
    # unit normal in T: e^{U-k} d_r ; length of circles 2 pi r e^{-U}; A(t,t) ds total = e^{U-k} d/dr( 2 pi r e^{-U} ) ; omega/u = e^{U-k} U_r
    At=np.exp(Uf(r0)-kf(r0))*2*np.pi*np.exp(-Uf(r0))*(1-r0*Ur(r0)); om=np.exp(Uf(r0)-kf(r0))*Ur(r0)*2*np.pi*r0*np.exp(-Uf(r0))
    rhs=-2*np.pi+At+om
    print('B  %-14s r0=%.2f  int|dlog u|^2 = %.10f   -2pi + int_c(A(t,t)+om/u) = %.10f'%(name,r0,I,rhs)); assert abs(I-rhs)<1e-7
    return I,kf
M=sp.Rational(3,10)
def Uc(r,z): return -M/sp.sqrt(r**2+z**2)
def kc(r,z): return -M**2*r**2/(2*(r**2+z**2)**2)
report('Curzon',Uc,kc,0.8)
# Schwarzschild in Weyl form: rod of half length M
def Us(r,z):
    a=sp.sqrt(r**2+(z-M)**2); b=sp.sqrt(r**2+(z+M)**2); return sp.log((a+b-2*M)/(a+b+2*M))/2
def ks(r,z):
    a=sp.sqrt(r**2+(z-M)**2); b=sp.sqrt(r**2+(z+M)**2); return sp.log(((a+b)**2-4*M**2)/(4*a*b))/2
report('Schwarzschild',Us,ks,0.5)
# two equal Curzon particles at z = +-h; k normalised to 0 at infinity
h=sp.Integer(1)
def U2(r,z): return -M/sp.sqrt(r**2+(z-h)**2)-M/sp.sqrt(r**2+(z+h)**2)
def k2(r,z):
    R1=r**2+(z-h)**2; R2=r**2+(z+h)**2
    return -M**2*r**2/2*(1/R1**2+1/R2**2)+2*M**2/(2*h)**2*((r**2+z**2-h**2)/sp.sqrt(R1*R2)-1)
report('two',U2,k2,0.6)
# ---------- (C) let r0 -> 0: cone angle at r = 0 is 2 pi beta with beta = lim e^{-k(0)}
I,kf=report('two',U2,k2,1e-4)
beta=float(np.exp(-kf(1e-9)))
print('C  two particles: beta = exp(-k(0)) = %.10f, 2 pi (beta - 1) = %.10f, int_T|dlog u|^2 = %.10f'%(beta,2*np.pi*(beta-1),I)); assert abs(2*np.pi*(beta-1)-I)<1e-5 and beta>1
print('all checks passed')
