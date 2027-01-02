# Independent check of (1.1) and of a trace-generalised form of (1.3) on REAL symmetric static vacuum metrics (Weyl class),
# with a nonspherical boundary surface Sigma (surface of revolution, symmetric in z -> -z) and its isometric embedding F in R^3.
#   g = e^{-2U}( e^{2k}(dr^2+dz^2) + r^2 dphi^2 ),  u = e^U
# For tr S = h != 0 the computation of Lemma H2 gives (X = u S(e^T) - u h e^T - w e^T + e^n grad u, w = d_nu u):
#   int_{Sigma^1} [ (1/2) u (|S|^2 - h^2) e^n - h e^T(u) - w h e^n ] dA = int_c ( u S(t,t) + w ) ds          (*)
# which reduces to (1.3) for h = 0.  (*) tests the sign of e, of the conormal and of the boundary term.
# (1.1): int_T |d log u|^2 dA_T = int_c ( S(t,t) + w/u ) ds   when chi(T^)=k'=1.
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
M=0.3
def mk(kind):
    if kind=='curzon':
        U=lambda r,z:-M/np.sqrt(r*r+z*z)
        k=lambda r,z:-M**2*r*r/(2*(r*r+z*z)**2)
    elif kind=='two':      # two particles at z=+-h
        h=0.35
        U=lambda r,z:-M/np.sqrt(r*r+(z-h)**2)-M/np.sqrt(r*r+(z+h)**2)
        def k(r,z):
            R1=r*r+(z-h)**2; R2=r*r+(z+h)**2
            return -M**2*r*r/2*(1/R1**2+1/R2**2)+2*M**2/(2*h)**2*((r*r+z*z-h*h)/np.sqrt(R1*R2)-1)
    elif kind=='schw':
        def U(r,z):
            a=np.sqrt(r*r+(z-M)**2); b=np.sqrt(r*r+(z+M)**2); return 0.5*np.log((a+b-2*M)/(a+b+2*M))
        def k(r,z):
            a=np.sqrt(r*r+(z-M)**2); b=np.sqrt(r*r+(z+M)**2); return 0.5*np.log(((a+b)**2-4*M*M)/(4*a*b))
    return U,k
# high order central differences
def D(f,x,h=1e-3):
    return (-f(x+3*h)+9*f(x+2*h)*(-1)*(-1)*(-1)*(-1)*0+0) if False else (f(x-2*h)-8*f(x-h)+8*f(x+h)-f(x+2*h))/(12*h)
def run(kind,a,b,c4):
    U,k=mk(kind)
    # curve: th in [0,pi], (r,z) = R(th)(sin th, cos th), R even under th->pi-th
    R=lambda t: a+b*np.cos(t)**2+c4*np.cos(t)**4
    rr=lambda t: R(t)*np.sin(t); zz=lambda t: R(t)*np.cos(t)
    lam=lambda t: np.exp(-U(rr(t),zz(t))+k(rr(t),zz(t)))               # conformal factor of the (r,z) part
    P  =lambda t: np.exp(-U(rr(t),zz(t)))*rr(t)                       # radius of the circle (= radius in R^3)
    rp=lambda t:D(rr,t); zp=lambda t:D(zz,t)
    sp=lambda t: lam(t)*np.sqrt(rp(t)**2+zp(t)**2)                    # ds/dth
    Pp=lambda t: D(P,t)
    uS=lambda t: np.exp(U(rr(t),zz(t)))
    # outward unit normal nu (pointing away from the origin): tangent T=(r',z')/sp; rotate: nu = (-z', r')/... sign so that nu.(r,z)>0
    def nu(t):
        n=np.array([-zp(t),rp(t)])/np.sqrt(rp(t)**2+zp(t)**2)
        s=np.sign(n[0]*rr(t)+n[1]*zz(t)); return s*n/lam(t)            # g-unit
    eps=1e-4
    def dnu(f,t):
        n=nu(t); r0,z0=rr(t),zz(t); g=lambda q:f(r0+q*n[0],z0+q*n[1]); return D(g,0.0,1e-3)
    w=lambda t: dnu(lambda r,z:np.exp(U(r,z)),t)
    # A_M(t,t), t = d_phi direction: nu(log P)
    Att=lambda t: dnu(lambda r,z: np.log(np.exp(-U(r,z))*r),t)
    # A_M(s,s), s = profile direction: normal curvature of the curve in the conformally flat 2-metric lam^2(dr^2+dz^2):
    def Ass(t):
        # kappa_g of curve w.r.t. nu: A(s,s) = <grad_s nu, s> = (1/lam)(kappa_e + d_{n_e} log lam), kappa_e euclidean with outward n_e
        r1,z1=rp(t),zp(t); r2,z2=D(rp,t),D(zp,t); v=np.sqrt(r1*r1+z1*z1)
        n=nu(t)*lam(t)
        kap=-( r2*n[0]+z2*n[1] )/v**2
        lf=lambda r,z: -U(r,z)+k(r,z)
        r0,z0=rr(t),zz(t)
        dl=D(lambda q: lf(r0+q*n[0],z0+q*n[1]),0.0,1e-3)
        return (kap+dl)/lam(t)
    # embedding in R^3 : profile (P(t), Z(t)), dZ/ds = -sqrt(1-(dP/ds)^2) (Z decreasing in th), outer normal n_F = (-Z_s, P_s) up to sign
    Ps=lambda t: Pp(t)/sp(t)
    Zs=lambda t: -np.sqrt(np.maximum(1-Ps(t)**2,0))
    # outer normal: n=( -Z_s , P_s ) -> at th=pi/2: P_s=0, Z_s=-1 -> n=(1,0). at th->0: P_s=1, Z_s=0 -> n=(0,1) = up. good
    AFtt=lambda t: -Zs(t)/P(t)                          # <d_t n,t> = n_P / P
    # A_F(s,s) = <dn/ds, tangent> = -Z_ss P_s + P_ss Z_s ; with angle: P_s=cos a, Z_s=-sin a -> n=(sin a, cos a), A(s,s)=da/ds
    ang=lambda t: np.arctan2(-Zs(t),Ps(t))
    AFss=lambda t: D(ang,t)/sp(t)
    en=lambda t: Ps(t)                                  # e = d_Z ; e^n = n_Z = P_s ; along c (th=pi/2): 0
    eTs=lambda t: Zs(t)                                 # e^T = Z_s * (unit tangent d_s)
    def integrand(t):
        Ss=Ass(t)-AFss(t); St=Att(t)-AFtt(t); h=Ss+St; u=uS(t); om=w(t)
        us=D(uS,t)/sp(t)
        return ( 0.5*u*(Ss**2+St**2-h*h)*en(t) - h*eTs(t)*us - om*h*en(t) )*2*np.pi*P(t)*sp(t)
    x,wg=leggauss(200); lo,hi=1e-2*0+1e-3,np.pi/2
    t=0.5*(hi-lo)*x+0.5*(hi+lo); I=np.sum(wg*np.array([integrand(ti) for ti in t]))*0.5*(hi-lo)
    th=np.pi/2; L=2*np.pi*P(th)
    Stt=Att(th)-AFtt(th)
    rhs=(uS(th)*Stt+w(th))*L
    # T = {z=0, r>=r0}
    r0=rr(th); Ur=lambda r: D(lambda q:U(q,0.0),r,1e-3*max(1,r)**0)
    f=lambda r: np.exp(-k(r,0.0))*r*Ur(r)**2
    IT=2*np.pi*(quad(f,r0,20*r0,epsabs=1e-12,limit=300)[0]+quad(f,20*r0,np.inf,epsabs=1e-12,limit=300)[0])
    r11=(Stt+w(th)/uS(th))*L
    conv=min(1-Ps(ti)**2 for ti in t)
    print('%-7s a=%.2f b=%.2f c=%.2f | (*) lhs %.8f rhs %.8f | (1.1) int_T %.8f  int_c %.8f | min(1-P_s^2)=%.1e'%(kind,a,b,c4,I,rhs,IT,r11,conv))
    return I,rhs,IT,r11
for kind in ['curzon','schw','two']:
    for (a,b,c4) in [(1.2,0.0,0.0),(1.2,0.25,0.0),(1.5,-0.25,0.1)]:
        run(kind,a,b,c4)
