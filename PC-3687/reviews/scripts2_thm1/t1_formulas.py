"""Formulas of 2.1 and 2.2: (2.1),(2.2),(R1)-(R3),(2.3)-(2.5),(2.10), residues, positivity, resultant."""
import random, sys, time
from mpmath import mp, mpf, mpc, quad, gamma, rgamma, hyp2f1, sin, pi
import sympy as sp
from mylib import *
t0=time.time()
setprec(200)
mp.dps = 30
random.seed(12345)
def mpq(z): return mpc(str(z.real.mid().str(40, radius=False)), str(z.imag.mid().str(40, radius=False)))
def toacb(z): 
    z=mpc(z); return acb(arb(mp.nstr(z.real,35)), arb(mp.nstr(z.imag,35)))
# --- series vs Arb library 2F1
mx=0
for _ in range(60):
    s=complex(random.uniform(-15,20),random.uniform(-6,6)); t=complex(random.uniform(-12,12),random.uniform(-5,5))
    a=NI(s,t); b=NI_lib(s,t); mx=max(mx,float((abs(a-b)/abs(b)).upper()))
print("my series vs Arb library 2F1 (N_I), max rel diff", mx)
# --- (2.1),(2.2) by quadrature
def u(v): return (1-v)/(1-v/4)
def Aq(s,t): return -s*quad(lambda v: u(v)**(-t)*v**(-s-1),[0,0.01,0.2,0.5,0.8,0.99,1])
def Bq(s,t): return mpf(3)/4*quad(lambda v: u(v)**(-t)*v**(-s)/(1-v/4),[0,0.01,0.2,0.5,0.8,0.99,1])
for (s,t) in [(mpc(-1.3,0.7),mpc(-0.4,1.1)),(mpc(-2.2,-0.3),mpc(-3.7,0.2)),(mpc(-3,2),mpc(-1,-1))]:
    A=gamma(1-s)*gamma(1-t)*mpq(NA(toacb(s),toacb(t))); B=gamma(1-s)*gamma(1-t)*mpq(NB(toacb(s),toacb(t)))
    print("(2.1)",mp.nstr(abs(A/Aq(s,t)-1),3)," (2.2)",mp.nstr(abs(B/Bq(s,t)-1),3))
    V=gamma(1-s)*gamma(1-t)*rgamma(1-s-t)*hyp2f1(-s,-t,1-s-t,mpf(1)/4)
    print("   definition of A in Sec.0:", mp.nstr(abs(A/V-1),3))
# --- (R1),(R2),(R3) in terms of N's at random complex points
def G1(z): return (1-acb(z)).gamma()
def A_(s,t): return G1(s)*G1(t)*NA(s,t)
def B_(s,t): return G1(s)*G1(t)*NB(s,t)
m=[0,0,0]
for _ in range(40):
    s=acb(random.uniform(-9,9),random.uniform(-3,3)); t=acb(random.uniform(-9,9),random.uniform(-3,3))
    r1=abs(s*B_(s,t)-(A_(s,t-1)-A_(s,t)))/(abs(A_(s,t-1))+abs(A_(s,t)))
    r2=abs(A_(s,t)+acb(4)*t/3*(B_(s,t+1)-B_(s,t)/4))/(abs(A_(s,t))+abs(B_(s,t+1)))
    r3=abs(A_(s,t+1)+A_(s,t-1)/4-(acb(5)/4+3*s/(4*t))*A_(s,t))/(abs(A_(s,t+1))+abs(A_(s,t-1)))
    for i,r in enumerate((r1,r2,r3)): m[i]=max(m[i],float(r.upper()))
print("(R1),(R2),(R3) max rel residual:",m)
m=0
for _ in range(40):
    s=acb(random.uniform(-9,9),random.uniform(-3,3)); t=acb(random.uniform(-9,9),random.uniform(-3,3))
    m=max(m,float((abs(NI(s,t)-NI(t,s))/abs(NI(s,t))).upper()))
print("crossing N_I(s,t)=N_I(t,s):",m)
# --- (2.3)
def Ahat(s,t): return G1(t)*NA(s,t)
print("(2.3): |t|*|Ahat/(-3t/4)^s -1| for Re t=-20,-80,-320,-1280, various s")
for s in [acb(-1.5,0.3),acb(0.5,1),acb(3.3,-2),acb(6,0),acb(9.7,1)]:
    row=[]
    for T in (20,80,320,1280):
        t=acb(-T,0.8)
        row.append(float((abs(Ahat(s,t)/((-acb(3)/4*t).log()*s).exp()-1)*T).mid()))
    print("   s=",complex(s)," ".join("%.4g"%x for x in row))
# --- (2.4),(2.5),(2.10)
print("(2.4) |s|*err_A, |s|^2*err_B ; (2.5) |s|^2*|N_B/N_A+1/s| ; (2.10) |s|*err   (max over a grid of t in [-1,2]+i[-1,1], Im s in [-2,2])")
q34=acb(3)/4
import itertools
for S in (20,40,80,160,320):
    ea=eb=er=e10=0
    for tr,ti,si,ds in itertools.product((-1,-0.5,0.7,2),(-1,0,0.6),(-2,0,1.3),(0,0.25,0.5,0.8)):
        s=acb(S+ds,si); t=acb(tr,ti); w=s+t
        f=acb.pi()*w.rgamma(); na=f*NA(s,t); nb=f*NB(s,t); lead=(q34.log()*t).exp()*(acb.pi()*w).sin()
        ea=max(ea,float((abs(na-lead)*abs(s)).mid())); eb=max(eb,float((abs(nb+lead/s)*abs(s)**2).mid()))
        wc=complex(w); d=abs(wc-round(wc.real))
        if d>=0.125: er=max(er,float((abs(nb/na+1/s)*abs(s)**2).mid()))
        if (tr,ti)!=(-0.5,0):
            h=acb(0.5); e10=max(e10,float((abs(f*NI(s,t)/((s+h)*(t+h))-lead)*abs(s)).mid()))
    print("   Re s=%4d : %.4g  %.4g   %.4g   %.4g"%(S,ea,eb,er,e10))
# --- 2.2 residues, exact polynomials
x,v=sp.symbols('t v')
Nmax=14
# a_n via exp-log recursion n a_n = t*sum_k (1-4^-k) a_{n-k}
a=[sp.Integer(1)]
for n in range(1,Nmax+1):
    a.append(sp.expand(x*sum((1-sp.Rational(1,4**k))*a[n-k] for k in range(1,n+1))/n))
b=[None]+[sp.expand(sp.Rational(3,4)*sum(sp.Rational(1,4**(n-1-j))*a[j] for j in range(n))) for n in range(1,Nmax+1)]
R=[None]+[sp.expand(((n+sp.Rational(1,2))*(x+sp.Rational(1,2))+1)*n*a[n]-b[n]) for n in range(1,Nmax+1)]
print("R1:",sp.factor(R[1]),"  R2:",sp.factor(R[2]))
print("resultant(R1,R2) =",sp.resultant(R[1],R[2],x), " claimed 185895/131072 =",sp.Rational(185895,131072))
y=sp.symbols('y')
ok=True;degs=[]
for n in range(1,Nmax+1):
    p=sp.Poly(R[n].subs(x,y+sp.Rational(1,2)),y); degs.append(p.degree()); ok&=all(c>0 for c in p.all_coeffs())
print("degrees",degs,"all coefficients in (t-1/2) positive:",ok)
# n a_n - t b_n >= 0 coefficientwise?
ok2=all(all(c>=0 for c in sp.Poly(sp.expand(n*a[n]-x*b[n]),x).all_coeffs()) for n in range(1,Nmax+1))
print("n a_n - t b_n has non-negative coefficients:",ok2)
# residues numerically: contour integral of M_I around s=n
def MI(s,t): return G1(s)*G1(t)*NI(s,t)
for n in (1,2,3,6,9):
  for t in (acb(0.5),acb(2.3,0.4),acb(-1.7,1)):
    M=64; tot=acb(0)
    for j in range(M):
        e=(acb(0,2)*acb.pi()*j/M).exp(); s=n+e*acb(0.3); tot+=MI(s,t)*e*acb(0.3)
    res=complex(tot/M); ex=complex(R[n].subs(x,sp.sympify(complex(t))).evalf())
    print("   Res_{s=%d} at t=%s: numeric %.10g%+.3gi exact %.10g%+.3gi  rel %.1e"%(n,complex(t),res.real,res.imag,ex.real,ex.imag,abs(res-ex)/abs(ex)))
print("time",time.time()-t0)
