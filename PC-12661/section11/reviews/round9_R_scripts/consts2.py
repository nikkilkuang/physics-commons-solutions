import numpy as np, math
from scipy.integrate import quad
# 1. kernel in Lemma B.4 at t=1/2 and the numbers 4.2, 2.54, 2.25
t=.5
I=quad(lambda p: t*abs(math.sin(p))/(1-2*t*math.cos(p)+t*t),-math.pi,math.pi,limit=400)[0]/math.pi
print("kernel",I,2/math.pi*math.log((1+t)/(1-t)),"-> |zhat|/R <=",2+math.pi*I)
print("second proof: 2+sqrt(log 4/3) =",2+math.sqrt(math.log(4/3)),"; rho_bar/R <=",1.4+math.sqrt(math.log(1.96/.96)))
# 2. gamma_0: (4 g Ymax/M)^(1/g)<=5/4 for ALL g>=gamma_0 ?  (monotone once 4 g Ymax/M > e)
def g0(M,R,ja):
    lA=math.log(4*8*R/M)+2*ja
    g=10.
    while (math.log(g)+lA)/g>math.log(1.25): g*=1.01
    return g,lA
for M,R,ja in [(math.e**3,1e6,1e3),(math.e**5,1e12,1e5)]:
    g,lA=g0(M,R,ja); gs=np.logspace(math.log10(g),math.log10(g)+6,2000)
    print("gamma_0=%.4g"%g,"holds for all larger:",bool(np.all((np.log(gs)+lA)/gs<=math.log(1.25)+1e-12)))
# 3. (N1),(N2): N<=3M, N=delta for lambda>=lambda_1, for 0<Y<=2Ymax, using logs
def lnG(Y,M,g):
    # tilde c_M: concave, =y for y<=M, const c1 for y>=2M; take piecewise linear-quadratic
    # G=int_0^Y g c^{g-1}; crude exact numerics in logs
    f=lambda y: np.where(y<=M,y,np.where(y>=2*M,1.5*M,M+ (y-M)-(y-M)**2/(2*M)))
    if Y<=M: return g*math.log(Y)
    ys=np.linspace(M,min(Y,2*M),4001); a=np.log(f(ys)); m=(g-1)*a[-1]
    I=np.trapezoid(np.exp((g-1)*a-m),ys) if hasattr(np,'trapezoid') else np.trapz(np.exp((g-1)*a-m),ys)
    tot=math.log(g)+m+math.log(I+max(0,Y-2*M))
    return np.logaddexp(g*math.log(M),tot)
def N(Y,lam,d,M,g):
    lc=lnG(Y,M,g)-g*math.log(d)-g*lam    # log of calligraphic G
    # varpi(s)=0 s<=0, s^2/2 on [0,1], s-1/2 s>=1
    if lc<=0: return d
    if lc>50: return d*math.exp((lc+math.log1p(.5*math.exp(-lc)))/g)
    G=math.exp(lc); s=G-1; v=s*s/2 if s<=1 else s-.5
    return d*(1+v)**(1/g)
for n in [3,5,8]:
    d=1/n; M=math.exp(n); R=1e4*M; ja=50; g,_=g0(M,R,ja); Ym=8*R*math.exp(2*ja); l1=math.log(2*M/d)+1
    Ys=np.exp(np.linspace(math.log(d)-3,math.log(2*Ym),400))
    mx=max(N(Y,0,d,M,g) for Y in Ys)/M; dv=max(N(Y,l1,d,M,g) for Y in Ys)/d
    print("n=%d gamma_0=%.1f max N/M=%.3f (<=3)  max N/delta at lambda_1: %.6f (=1)"%(n,g,mx,dv))
# 4. Lemma 6.3 with sample constants: choose eps/theta1, A0 as in (iv); check the three conditions, compute t*, Phi0
def lemma63(C1,C2,cI,d,M):
    th=min(cI/8,math.sqrt(d*cI**2/(24*36*4*M)))
    A0=1.
    ok=lambda A0: all([
        all(math.sqrt(2)*C1+2*C2*A**.5+2*th*A**(2/3)<=.5*cI*A**(2/3)*(1+1e-12) for A in A0*np.logspace(0,30,400)),
        24*M/(d*cI**2)*(9*C1**2*A0**(-1/3)+36*C2**2*A0**(2/3))<=A0/4])
    while not ok(A0): A0*=1.5
    C4=(C1+C2*math.sqrt(2)*A0**(5/12)*A0**(1/12)+th*math.sqrt(2)*A0**(5/12)*A0**.25)/A0**.25
    c5=d*cI**2/(4*math.sqrt(2)*C4); ts=12*A0**(-1/12)/c5; Phi0=C1+C2*A0**.5+th*A0**(2/3)
    return th,A0,ts,Phi0
for n in [3,5,8]:
    d=1/n;M=math.exp(n)
    print("n=%d theta_1=%.3g A0=%.3g t*=%.3g Phi0=%.3g"%((n,)+lemma63(5.,3+5/math.sqrt(d),.5,d,M)))
