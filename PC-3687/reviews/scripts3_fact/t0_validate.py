"""Validation of mylib against the DEFINITIONS (integrals, scipy/mpmath quadrature) and against exact residues."""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import mpmath as mp, random, sympy as sp
from mylib import *
setprec(200); mp.mp.dps = 30
random.seed(5)
def V(s,t): return mp.gamma(1-s)*mp.gamma(1-t)/mp.gamma(1-s-t)
def A(s,t): return -s*mp.quad(lambda v: ((1-v)/(1-v/4))**(-t)*v**(-s-1),[0,0.5,1])      # (2.1), Re s<0, Re t<1
def beta_q(s): return mp.quad(lambda z: z**(-s)/(1+z),[0,0.5,1])
def f_q(s): return mp.quad(lambda z: z**(-s)*(1-z)**(-mp.mpf(7)/2)*mp.exp(-z/(1-z)),[0,0.3,0.6,0.8,0.9,0.95,1])
e1=e2=e3=e4=0
for _ in range(6):
    s=mp.mpc(random.uniform(-3,-0.6),random.uniform(-2,2)); t=mp.mpc(random.uniform(-3,0.4),random.uniform(-2,2))
    a=A(s,t); b=(A(s,t-1)-a)/s
    MI=((s+0.5)*(t+0.5)+1)*a+b; NI=MI/(mp.gamma(1-s)*mp.gamma(1-t))
    e1=max(e1,abs(mp.mpc(complex(N_I(acb(s.real,s.imag),acb(t.real,t.imag))))/NI-1))
    e2=max(e2,abs(complex(beta(acb(s.real,s.imag)))/complex(beta_q(s))-1)); e3=max(e3,abs(complex(f_fun(acb(s.real,s.imag)))/complex(f_q(s))-1))
    MII=(s+0.5)*(t+0.5)*(V(s,t)+beta_q(s)/4+beta_q(t)/4)+(f_q(s)+f_q(t)-f_q(mp.mpf(-0.5)))/100
    e4=max(e4,abs(complex(N_II(acb(s.real,s.imag),acb(t.real,t.imag)))/complex(MII/(mp.gamma(1-s)*mp.gamma(1-t)))-1))
print("max rel. deviation from the integral definitions: N_I %.1e, beta %.1e, f %.1e, N_II %.1e"%(e1,e2,e3,e4))
# residues: N(s,n) = (-1)^n (n-1)! R_n(s) / Gamma(1-s)
x=sp.symbols('x')
kap=[sp.binomial(0,0)]
ser=sp.series(sp.exp(-x/(1-x))*(1-x)**sp.Rational(-7,2),x,0,6).removeO()
kap=[ser.coeff(x,n) for n in range(6)]
def RII(n): return (n+sp.Rational(1,2))*(x+sp.Rational(1,2))*(sp.rf(x,n)/sp.factorial(n-1)+sp.Rational((-1)**n,4))-kap[n-1]/100
def RI(n):
    v=sp.symbols('v'); h=sum(sp.binomial(x+j-1,j)*v**j for j in range(n+1)).expand(func=True); g=sum(sp.binomial(x,j)*(-v/4)**j for j in range(n+1)).expand(func=True)
    ht=sp.expand(sp.expand(h*g)); an=ht.coeff(v,n)
    bn=sp.Rational(3,4)*sum(ht.coeff(v,j)*sp.Rational(1,4)**(n-1-j) for j in range(n))
    return sp.expand(((n+sp.Rational(1,2))*(x+sp.Rational(1,2))+1)*n*an-bn)
m=0
for n in (1,2,3,4):
    PI=sp.Poly(sp.expand(RI(n)),x); PII=sp.Poly(sp.expand(sp.expand_func(RII(n))),x)
    for s in (acb(0.3,0.7),acb(-1.7,0.2),acb(2.4,-1.1)):
        for P,NN in ((PI,N_I),(PII,None)):
            tt=acb(n)+acb(2)**(-90)
            val=(NN(s,tt) if NN else N_II(s,tt)); ex=acb(0)
            for c in P.all_coeffs(): ex=ex*s+acb(fmpq(int(c.p),int(c.q)))
            ex=ex*(-1)**n*math.factorial(n-1)*(1-s).rgamma()
            m=max(m,abs(complex(val/ex-1)))
print("N(s,n) against (-1)^n (n-1)! R_n(s)/Gamma(1-s), n=1..4: max rel. dev. %.1e"%m)
print("R1_I =",sp.factor(RI(1)),"; R2_I =",sp.factor(RI(2)),"; resultant",sp.resultant(sp.expand(RI(1)),sp.expand(RI(2)),x))
R1=sp.expand(RII(1)); R2=sp.expand(sp.expand_func(RII(2)))
print("R1_II =",R1,"; R2_II =",R2,"; resultant",sp.resultant(R1,R2,x)," R1_II==3/2(x+1/2)(x-1/4)-1/100:",sp.expand(R1-(sp.Rational(3,2)*(x+sp.Rational(1,2))*(x-sp.Rational(1,4))-sp.Rational(1,100)))==0," R2_II==5/2(x+1/2)^3-1/40:",sp.expand(R2-(sp.Rational(5,2)*(x+sp.Rational(1,2))**3-sp.Rational(1,40)))==0)
print("zeros of R1_II",[sp.N(r,8) for r in sp.solve(R1,x)]," real zeros of R2_II",[sp.N(r,8) for r in sp.real_roots(sp.Poly(R2,x))])
