"""Referee check of Section 6.6 (M_III) -- independent of the authors' script.
(a) residues of M_III by contour integration versus R_n;  (b) exact algebra for R_1, R_2, degree, positivity;
(c) three reflection/duplication formulas;  (d) (6.1) and the limit for Re s<=0, with fitted decay exponents;  (e) expansion of Phi."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import random
from fractions import Fraction as Fr
import mpmath as mp, sympy as sp
mp.mp.dps=40
random.seed(12345)
h=mp.mpf(1)/2
def V(s,t): return mp.gamma(1-s)*mp.gamma(1-t)*mp.rgamma(1-s-t)
def M3(s,t): return (s-3*h)**2*(t-3*h)**2*V(s,t)+(s+h)**2*(t+h)**2*(V(s,t/2)+V(s/2,t))
def r(n,x): return mp.rf(x,n)/mp.factorial(n-1)
def R(n,t): return (n-3*h)**2*(t-3*h)**2*r(n,t)+(n+h)**2*(t+h)**2*(r(n,t/2)+(2*r(n//2,t) if n%2==0 else 0))
# (a) contour integral
worst=0
for n in range(1,9):
    for _ in range(3):
        t=mp.mpc(random.uniform(-3,3),random.uniform(0.2,2))
        K=64; rad=mp.mpf('0.3')
        I=sum(M3(n+rad*mp.expjpi(2*mp.mpf(k)/K),t)*rad*mp.expjpi(2*mp.mpf(k)/K) for k in range(K))/K
        worst=max(worst,abs(I/R(n,t)-1))
print("(a) residue at s=n by contour integral versus R_n(t), n=1..8, random complex t: max rel. error",mp.nstr(worst,3))
# simple poles: second Laurent coefficient
worst=0
for n in range(1,9):
    t=mp.mpc(random.uniform(-3,3),random.uniform(0.2,2)); K=64; rad=mp.mpf('0.3')
    I=sum(M3(n+rad*mp.expjpi(2*mp.mpf(k)/K),t)*(rad*mp.expjpi(2*mp.mpf(k)/K))**2 for k in range(K))/K
    worst=max(worst,abs(I/R(n,t)))
print("    coefficient of (s-n)^(-2) relative to R_n:",mp.nstr(worst,3))
# symmetry, reality
s,t=mp.mpc('0.3','1.7'),mp.mpc('-1.2','0.4')
print("    |M(s,t)-M(t,s)|/|M|=",mp.nstr(abs(M3(s,t)-M3(t,s))/abs(M3(s,t)),3)," |M(s*,t*)-M*|/|M|=",mp.nstr(abs(M3(mp.conj(s),mp.conj(t))-mp.conj(M3(s,t)))/abs(M3(s,t)),3))
# (b) exact
T=sp.symbols('T')
def rs(n,x): return sp.prod([x+j for j in range(n)])/sp.factorial(n-1)
def Rs(n):
    a=sp.Rational(2*n-3,2)**2*(T-sp.Rational(3,2))**2*rs(n,T)
    b=sp.Rational(2*n+1,2)**2*(T+sp.Rational(1,2))**2*(rs(n,T/2)+(2*rs(n//2,T) if n%2==0 else 0))
    return sp.Poly(sp.expand(a+b),T)
R1,R2=Rs(1),Rs(2)
print("(b) R_1 =",sp.factor(R1.as_expr()),"; claimed form:",sp.simplify(R1.as_expr()-T*(sp.Rational(1,4)*(T-sp.Rational(3,2))**2+sp.Rational(9,8)*(T+sp.Rational(1,2))**2))==0)
q1=sp.quo(R1,sp.Poly(T,T))
print("    zeros of R_1/t:",[complex(z) for z in sp.nroots(q1)],"; R_2 there:",[complex(R2.as_expr().subs(T,z)) for z in sp.nroots(q1)],"; formula t(t+1/2)^2(7t+232)/16:",[complex((T*(T+sp.Rational(1,2))**2*(7*T+232)/16).subs(T,z)) for z in sp.nroots(q1)])
print("    degree R_n = n+2 for n<=12:",all(Rs(n).degree()==n+2 for n in range(1,13)),"; M_III(s,0)-[9/4 (s-3/2)^2+1/2 (s+1/2)^2] at a random point:",mp.nstr(M3(s,mp.mpf(0))-(mp.mpf(9)/4*(s-3*h)**2+h*(s+h)**2),3))
# leading coefficient: (n-3/2)^2/(n-1)! + (n+1/2)^2 2^-n/(n-1)!  > 0
print("    leading coefficients check:",all(Rs(n).LC()==sp.Rational(2*n-3,2)**2/sp.factorial(n-1)+sp.Rational(2*n+1,2)**2/sp.factorial(n-1)/2**n for n in range(1,13)))
# (c) three formulas
worst=[0,0,0]
for _ in range(60):
    s=mp.mpc(random.uniform(-6,6),random.uniform(-3,3)); t=mp.mpc(random.uniform(-3,3),random.uniform(-2,2))
    f=mp.sinpi(s)*mp.rgamma(1-t)
    a=[f*V(s,t),f*V(s/2,t),f*V(s,t/2)]
    b=[mp.gamma(s+t)*mp.rgamma(s)*mp.sinpi(s+t),mp.gamma(s/2+t)*mp.rgamma(s/2)*(mp.sinpi(s+t)+mp.sinpi(t)),mp.sqrt(mp.pi)*mp.mpf(2)**t*mp.rgamma((1-t)/2)*mp.gamma(s+t/2)*mp.rgamma(s)*mp.sinpi(s+t/2)]
    for i in range(3): worst[i]=max(worst[i],abs(a[i]/b[i]-1))
print("(c) three formulas before (6.1), 60 random complex points: max rel. errors",[mp.nstr(w,3) for w in worst])
# (d) (6.1)
q=lambda t:(t+h)**2*mp.mpf(2)**(-t)
p=lambda t:(t-3*h)**2+q(t)
def lg(z): return mp.loggamma(z)
def Z(s,t):   # sin(pi s) M/(Gamma(1-t) s^(t+2)) through the exact formulas (no overflow); the exponent uses log-gamma
    L=mp.log(s)
    A=(s-3*h)**2*(t-3*h)**2*mp.exp(lg(s+t)-lg(s)-(t+2)*L)*mp.sinpi(s+t)
    B=(s+h)**2*(t+h)**2*mp.exp(lg(s/2+t)-lg(s/2)-(t+2)*L)*(mp.sinpi(s+t)+mp.sinpi(t))
    C=(s+h)**2*(t+h)**2*mp.sqrt(mp.pi)*mp.mpf(2)**t*mp.rgamma((1-t)/2)*mp.exp(lg(s+t/2)-lg(s)-(t+2)*L)*mp.sinpi(s+t/2)
    return A+B+C
s,t=mp.mpc('7.3','0.6'),mp.mpc('1.7','0.3')
print("(d) Z through the exact formulas versus definition:",mp.nstr(abs(Z(s,t)/(mp.sinpi(s)*M3(s,t)*mp.rgamma(1-t)/s**(t+2))-1),3))
for t in (mp.mpf('0.6'),mp.mpf('1.0'),mp.mpf('1.5'),mp.mpc('1.5','0.4'),mp.mpc('2.7','-0.8'),mp.mpf('4.3')):
    out=[]; prev=None
    for S in (1e2,1e3,1e4,1e5):
        m=0
        for th in (0,0.01,0.1,0.3,0.45,0.5,-0.2,-0.5):
            for off in (mp.mpf('0.0'),mp.mpf('0.37'),mp.mpf('0.81')):
                s=(mp.mpf(S)+off)*mp.expjpi(th)
                e=abs(Z(s,t)-(p(t)*mp.sinpi(s+t)+q(t)*mp.sinpi(t)))/mp.exp(mp.pi*abs(s.imag))
                m=max(m,e)
        out.append(m)
    ex=[float(mp.log10(out[i]/out[i+1])) for i in range(3)]
    print("    (6.1), t=%s: sup error/e^{pi|Im s|} at |s|=1e2..1e5: %s; observed decay exponents %s; claimed c=min(1,Re t/2)=%s"%(mp.nstr(t,4),[mp.nstr(o,3) for o in out],["%.3f"%e for e in ex],mp.nstr(min(mp.mpf(1),mp.re(t)/2),4)))
def W(s,t):   # M/(Gamma(1-t)(-s)^t s^2) for Re s<=0
    L=mp.log(-s)
    return ((s-3*h)**2*(t-3*h)**2*mp.exp(lg(1-s)-lg(1-s-t)-t*L)+(s+h)**2*(t+h)**2*(mp.exp(lg(1-s/2)-lg(1-s/2-t)-t*L)+mp.sqrt(mp.pi)*mp.mpf(2)**t*mp.rgamma((1-t)/2)*mp.exp(lg(1-s)-lg(1-s-t/2)-t*L)))/s**2
s=mp.mpc('-6.3','2.6'); t=mp.mpc('1.7','0.3'); print("    W versus definition:",mp.nstr(abs(W(s,t)/(M3(s,t)*mp.rgamma(1-t)/((-s)**t*s**2))-1),3))
for t in (mp.mpf('0.6'),mp.mpf('1.0'),mp.mpf('1.5'),mp.mpc('2.7','-0.8')):
    out=[max(abs(W(-mp.mpf(S)*mp.expjpi(th),t)-p(t)) for th in (0,0.1,0.3,0.5,-0.5,-0.25)) for S in (1e2,1e3,1e4,1e5)]
    print("    limit for Re s<=0, t=%s: sup|M/(..)-p| at |s|=1e2..1e5: %s"%(mp.nstr(t,4),[mp.nstr(o,3) for o in out]))
# (e) expansion of Phi
x,tau,e=sp.symbols('x tau e',real=True)
tt=sp.Rational(3,2)+e*tau; qq=(tt+sp.Rational(1,2))**2*2**(-tt); pp=(tt-sp.Rational(3,2))**2+qq
Phi=pp*sp.cos(sp.pi*(e*x+e*tau))-qq*sp.cos(sp.pi*e*tau)
c2=sp.simplify(sp.diff(Phi,e,2).subs(e,0)/2); c1=sp.simplify(sp.diff(Phi,e,1).subs(e,0)); c0=sp.simplify(Phi.subs(e,0))
print("(e) Phi: order 0:",c0,", order 1:",c1,", order 2 minus claimed:",sp.simplify(c2+sp.pi**2/sp.sqrt(2)*(x**2+2*tau*x-sp.sqrt(2)/sp.pi**2*tau**2)))
print("    q(3/2)-sqrt2 =",sp.simplify(qq.subs(e,0)-sp.sqrt(2)),"; Phi(x,0)+2 sqrt2 sin^2(pi x/2) =",sp.simplify(sp.sqrt(2)*sp.cos(sp.pi*x)-sp.sqrt(2)+2*sp.sqrt(2)*sp.sin(sp.pi*x/2)**2))
