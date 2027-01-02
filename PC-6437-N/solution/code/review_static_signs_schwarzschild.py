# Sign check of N.(1.1)-(1.3)/(2.1) on a non-round axisymmetric surface r=R(th) in the Schwarzschild slice (static vacuum).
# Gauss+Codazzi form: with |A_F|^2 := H^2-2K (flat filling) one needs  Lap_S u + H u_nu = u*( (|A_M|^2-H^2)/2 + K )
# and  u*(div A_M - dH)(X) = X(u_nu) - A_M(grad u, X).
import mpmath as mp
mp.mp.dps=40
m=mp.mpf('0.3')
Rf=lambda th: 2+mp.mpf('0.25')*mp.cos(th)+mp.mpf('0.1')*mp.cos(2*th)
f=lambda r: 1-2*m/r
u=lambda r: mp.sqrt(f(r))
D=lambda fn,x,n=1: mp.diff(fn,x,n)
# profile curve: metric dr^2/f + r^2 dth^2 + r^2 sin^2 dphi^2
def E(th): # g_thth induced
    R=Rf(th);Rp=D(Rf,th); return Rp**2/f(R)+R**2
def G(th): return (Rf(th)*mp.sin(th))**2
def normal(th): # outward unit normal (nu^r,nu^th) : orthogonal to (R',1)
    R=Rf(th);Rp=D(Rf,th)
    # covector n=(1,-R')/|.|
    nn=mp.sqrt(f(R)+Rp**2/R**2)
    return f(R)/nn, -Rp/(R**2)/nn
def u_nu(th):
    R=Rf(th); nr,_=normal(th)
    return nr*m/(R**2*u(R))
def A(th): # A(X,Y)=<D_X nu,Y>; A_thth, A_phph
    R=Rf(th);Rp=D(Rf,th);Rpp=D(Rf,th,2)
    fp=2*m/R**2
    nn=mp.sqrt(f(R)+Rp**2/R**2)
    # A_tt = - n_k (gamma''^k + Gamma^k_ij g'^i g'^j)
    Gr_rr=-fp/(2*f(R)); Gr_tt=-R*f(R); Gt_rt=1/R
    ar=Rpp+Gr_rr*Rp**2+Gr_tt; at=2*Gt_rt*Rp
    Att=-(ar*1+at*(-Rp))/nn
    # A_phph = 1/2 nu(g_phph)
    nr,nt=normal(th)
    App=nr*R*mp.sin(th)**2+nt*R**2*mp.sin(th)*mp.cos(th)
    return Att,App
def H(th):
    a,b=A(th); return a/E(th)+b/G(th)
def A2(th):
    a,b=A(th); return (a/E(th))**2+(b/G(th))**2
def K(th): # metric E dth^2+G dphi^2
    sg=lambda x: mp.sqrt(G(x)); se=lambda x: mp.sqrt(E(x))
    return -D(lambda x: D(sg,x)/se(x),th)/(se(th)*sg(th))
def LapS(fn,th):
    w=lambda x: mp.sqrt(G(x)/E(x))*D(fn,x)
    return D(w,th)/mp.sqrt(E(th)*G(th))
for th in (mp.mpf('0.7'),mp.mpf('1.4'),mp.mpf('2.3')):
    us=lambda x: u(Rf(x))
    lhs=LapS(us,th)+H(th)*u_nu(th); rhs=us(th)*((A2(th)-H(th)**2)/2+K(th))
    # Codazzi: div A (theta comp) for diagonal A: D_t(A^t_t)+ (G'/2G)(A^t_t-A^p_p)
    Amix=lambda x: A(x)[0]/E(x); Bmix=lambda x: A(x)[1]/G(x)
    divA=D(Amix,th)+D(G,th)/(2*G(th))*(Amix(th)-Bmix(th))
    l2=us(th)*(divA-D(H,th)); r2=D(u_nu,th)-Amix(th)*D(us,th)
    print(mp.nstr(th,3),mp.nstr(lhs-rhs,5),mp.nstr(lhs,8),' | ',mp.nstr(l2-r2,5),mp.nstr(l2,8))
