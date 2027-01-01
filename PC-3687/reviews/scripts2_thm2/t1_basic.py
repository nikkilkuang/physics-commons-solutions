# beta, f, V: definitions vs. closed forms; (3.1),(3.2); constants; residues; kappa_n; resultant; Lemma 3
import sys; sys.path.insert(0,'reviews/scripts2_thm2')
from lib2 import *
import mpmath as mp, sympy as sp, random
from fractions import Fraction
mp.mp.dps = 25; ctx.prec = 150
random.seed(1)
print("== beta,f: integral definition vs closed form (Re s<1)")
def beta_int(s): return mp.quad(lambda z: z**(-s)/(1+z), [0,0.01,0.1,0.5,1])
def f_int(s):
    # z=x/(1+x) => int x^{-s}(1+x)^{s+3/2} e^{-x}; do it from the original definition instead
    return mp.quad(lambda z: z**(-s)*(1-z)**mp.mpf(-3.5)*mp.exp(-z/(1-z)), [0,0.01,0.1,0.3,0.6,0.8,0.9,0.95,0.98,1])
mb=mf=0
for _ in range(12):
    s = mp.mpc(random.uniform(-3,0.3), random.uniform(-2,2))
    b1, b2 = beta_int(s), beta(s)
    f1, f2 = f_int(s), f(s)
    mb=max(mb,abs(C(b1)-C(b2))/abs(C(b2))); mf=max(mf,abs(C(f1)-C(f2))/abs(C(f2)))
print(" max rel err beta %.1e  f %.1e"%(mb,mf))
print("== (3.1),(3.2)")
m1=0; m2=0
for _ in range(4000):
    s=complex(random.uniform(-30,30),random.uniform(-10,10))
    e=abs(C(beta(s)+beta(1-A(s))) - C(acb.pi()/(A(s)*acb.pi()).sin()))/max(1e-300,abs(C(acb.pi()/(A(s)*acb.pi()).sin())))
    m1=max(m1,e)
    if s.real<=1: m2=max(m2,abs(C(beta(s)))*abs(1-s))
print(" (3.1) rel err %.1e ; sup |beta(s)(1-s)| on Re s<=1: %.6f (claim <=1)"%(m1,m2))
print(" beta(1/4)=%.6f (<0.976)  beta(-1/8)=%.6f (<0.603)  beta(-1/2)=%.6f = 2-pi/2=%.6f"%(C(beta(0.25)).real,C(beta(-0.125)).real,C(beta(-0.5)).real,2-mp.pi/2))
print("== residue of beta at n, f at n (contour integral, radius .3)")
def res(F,n,R=0.3,N=64):
    import cmath, math
    tot=0
    for k in range(N):
        e=cmath.exp(2j*math.pi*(k+0.5)/N); tot+=C(F(n+R*e))*R*e
    return tot/N
for n in range(1,7):
    kn = mp.laguerre(n-1,mp.mpf(5)/2,1)
    print("  n=%d res beta %.10f (claim %d)  res f %.10f  -kappa_n %.10f"%(n,res(beta,n).real,(-1)**n,res(f,n).real,-kn))
print("== kappa_n bound 3.2 n^{5/4}, and positivity")
# exact recurrence for Laguerre L_k^{(a)}(1), a=5/2
from flint import fmpq
a=fmpq(5,2)
L0=fmpq(1); L1=1+a-1
kap=[None,L0,L1]
for k in range(1,2000):
    kap.append(((2*k+1+a-1)*kap[-1]-(k+a)*kap[-2])/(k+1))
mx=max((abs(float(int(kap[n].p)/int(kap[n].q)))/n**1.25,n) for n in range(2,2000))
print("  max_{2<=n<2000}|kappa_n|/n^{5/4} = %.4f at n=%d"%mx)
# steps of explicit bound
import math
sup=(7/(2*math.e))**1.75; b0=2*math.sqrt(math.sqrt(0.5))/math.pi; phi0=1.65
print("  sup const %.4f (<=1.56), b0 %.4f (>=0.535), total const %.4f (<=3.2)"%(sup,b0,math.e/(2*math.pi)*(2*phi0*1.56+0.8*0.535**-3.5*phi0**-2.5)))
print("  p_n>=sqrt(n)/2:", all(math.exp(math.lgamma(n+.5)-math.lgamma(.5)-math.lgamma(n))>=0.5*math.sqrt(n)*(1-1e-12) for n in range(1,5000)))
print("== residue polynomial R_n(t): contour integral of M_II vs formula, positivity")
def Rn(n,t):
    t=A(t); p=acb(1)
    for j in range(n): p=p*(t+j)
    return (acb(n)+HALF)*(t+HALF)*(p/acb(math.factorial(n-1))+acb((-1)**n)/4)-acb(arb(int(kap[n].p))/arb(int(kap[n].q)))/100
err=0
for n in range(1,9):
    for _ in range(4):
        t=complex(random.uniform(-2,3.0),random.uniform(-1,1))+0.03
        if abs(t-round(t.real))<0.05: continue
        r1=res(lambda s: M2(s,t),n,R=0.3,N=96); r2=C(Rn(n,t)); err=max(err,abs(r1-r2)/abs(r2))
print("  max rel err residues %.1e"%err)
# exact positivity: Taylor coefficients in x=t-1/2 all >0
x=sp.symbols('x')
from flint import fmpq_poly
ok=True; minratio=9
for n in range(1,301):
    P=fmpq_poly([1])
    for j in range(n): P=P*fmpq_poly([fmpq(1,2)+j,1])
    P=P*fmpq(1,math.factorial(n-1))+fmpq((-1)**n,4)
    P=P*fmpq_poly([1,1])*fmpq(2*n+1,2)-kap[n]/100
    if P.degree()!=n+1 or any(c<=0 for c in P.coeffs()): ok=False; print("  FAIL n",n)
    lower=fmpq(1)
    v=P(fmpq(0)); bound=n**1.5/4-0.032*n**1.25
    minratio=min(minratio,float(int(v.p))/float(int(v.q))/bound if n<140 else 9)
print("  n<=300: degree n+1 and all Taylor coeffs at t=1/2 positive:",ok, "; min R_n(1/2)/(lower bound of 3.3) = %.3f"%minratio)
t=sp.symbols('t')
R1=sp.Rational(3,2)*(t+sp.Rational(1,2))*(t-sp.Rational(1,4))-sp.Rational(1,100)
R2=sp.Rational(5,2)*(t+sp.Rational(1,2))*(t*(t+1)+sp.Rational(1,4))-sp.Rational(5,2)/100
print("  R1=",sp.expand(R1)," R2=",sp.expand(R2)," resultant",sp.resultant(sp.expand(R1),sp.expand(R2),t), sp.Rational(-461057,5120000))
