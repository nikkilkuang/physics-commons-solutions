"""M_III: (1) symmetry, (2) residue polynomials R_n(t) (exact combinatorial form) against N(s=n,t), degree and positivity of ALL coefficients of R_n(1/2+x) or a direct minimum,
(3) exact formula  pi N/Gamma(w) = [P-q0 s^2 rho(s,t)-q0 t^2 rho(t,s)] sin(pi w) - q0 s^2 rho(s,t) sin(pi t) - q0 t^2 rho(t,s) sin(pi s), rho(s,t)=G(s)G(s/2+t)/(G(s/2)G(s+t)),
(4) limit s->infinity: zeros satisfy sin(pi w)=kappa(t) sin(pi t), kappa=q0 2^-t/(p-q0 2^-t), kappa<=1 for real t>=1/2 with equality only at 3/2, (5) no common zero of R_1,R_2 (no constant zeros)."""
import os; os.environ["OMP_NUM_THREADS"]="1"
from m3 import *
import random, math, mpmath as mp
random.seed(5)
def poch(x,n):
    r=acb(1)
    for k in range(n): r*=x+k
    return r
def fac(n): return acb(math.factorial(n))
def R(n,t):
    t=acb(t); r=P(acb(n),t)*poch(t,n)/fac(n-1)-Q0*t*t*poch(t/2,n)/fac(n-1)
    if n%2==0: r-=Q0*2*acb(n)**2*poch(t,n//2)/fac(n//2-1)
    return r
def rho(s,t): return s.gamma()*(s/2+t).gamma()*(s/2).rgamma()*(s+t).rgamma()
e1=e2=e3=0
for _ in range(60):
    s=acb(random.uniform(-6,8),random.uniform(-3,3)); t=acb(random.uniform(-6,8),random.uniform(-3,3))
    a,b=N(s,t),N(t,s); e1=max(e1,abs(complex((a-b)/a)))
    pi=acb.pi(); w=s+t; r1,r2=rho(s,t),rho(t,s)
    f=(P(s,t)-Q0*s*s*r1-Q0*t*t*r2)*(pi*w).sin()-Q0*s*s*r1*(pi*t).sin()-Q0*t*t*r2*(pi*s).sin()
    e3=max(e3,abs(complex(f/(a*pi*w.rgamma())-1)))
for n in range(1,13):
    for _ in range(5):
        t=acb(random.uniform(0.6,7),random.uniform(-2,2))
        # N(n,t)=d'(n)d(t)R_n(t) with d=1/Gamma(1-.): d'(n)= derivative of 1/Gamma(1-s) at n = (-1)^n (n-1)!
        lhs=N(acb(n)+acb(2)**-120,t); rhs=acb((-1)**n)*fac(n-1)*(1-t).rgamma()*R(n,t); e2=max(e2,abs(complex(lhs/rhs-1)))
print("symmetry N(s,t)=N(t,s): %.1e ; N(n,t)=d'(n)d(t)R_n(t), n<=12: %.1e ; exact formula: %.1e"%(e1,e2,e3))
mp.mp.dps=30
L=mp.log(2); p=lambda t: 1-L*(t-1.5)+(t-mp.mpf(3)/2)**2/2; kap=lambda t: mp.sqrt(2)*2**(-t)/(p(t)-mp.sqrt(2)*2**(-t))
ks=[(kap(mp.mpf(k)/200),k/200) for k in range(100,4001)]; print("max kappa(t) on [1/2,20]: %s at t=%s ; next to it (|t-3/2|>=0.1): %s"%(mp.nstr(max(ks)[0],12),max(ks)[1],mp.nstr(max(k for k in ks if abs(k[1]-1.5)>=0.1)[0],6)))
# coefficients of R_1,R_2
import sympy as sp
x=sp.symbols('x'); c=sp.Rational(1,2); l=sp.log(2); c1=-l-3*c; c0=1+sp.Rational(3,2)*l+sp.Rational(9,4)*c; q0=sp.sqrt(2)
PP=lambda s,t: c*s**2*t**2+c1*(s**2*t+s*t**2)+c0*(s**2+t**2)+4*s*t+(s+t)
R1=sp.expand(PP(1,x)*x-q0*x**2*x/2); R2=sp.expand(PP(2,x)*x*(x+1)-q0*x**2*(x/2)*(x/2+1)-q0*2*4*x)
print("R_1/t roots:",[complex(r) for r in sp.Poly(sp.expand(R1/x),x).nroots()],"R_2/t roots:",[complex(r) for r in sp.Poly(sp.expand(R2/x),x).nroots()])
print("R_1 has the factor t, R_2 has the factor t: common zero t=0 ->", sp.simplify(R1.subs(x,0)),sp.simplify(R2.subs(x,0)))
