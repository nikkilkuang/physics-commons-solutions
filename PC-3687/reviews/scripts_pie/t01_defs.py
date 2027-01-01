"""Check (2.1), the Kummer form of f, continuation, residues against direct quadrature of the defining integrals (mpmath)."""
import sys; sys.path.insert(0,'reviews/scripts_pie')
from lib_pie import *
import mpmath as mp, random
ctx.prec=400; mp.mp.dps=30
random.seed(1)
Phi=lambda z:1/((1+z)*(2-z))
def toc(x): return mp.mpc(str(x.real.mid().str(40,radius=False)),str(x.imag.mid().str(40,radius=False)))
def quadJ(s,t):
    # substitution removes end point singularities
    g=lambda z: z**(-s)*(1-z)**(-t)*Phi(z)
    return mp.quad(g,[0,0.001,0.1,0.5,0.9,0.999,1])
mx=0
for _ in range(12):
    s=mp.mpc(random.uniform(-6,0.4),random.uniform(-4,4)); t=mp.mpc(random.uniform(-6,0.4),random.uniform(-4,4))
    J=quadJ(s,t)
    S,T=C(complex(s)),C(complex(t)); s=mp.mpc(complex(s)); t=mp.mpc(complex(t))
    j,_t=j_series(S,T)
    val=toc(j*(1-S).gamma()*(1-T).gamma())
    mx=max(mx,abs(val-quadJ(s,t))/abs(val))
print("max rel. deviation  J(quadrature) vs series (2.1):",mp.nstr(mx,3))
mx=0
for _ in range(12):
    s=complex(random.uniform(-12,0.9),random.uniform(-8,8)); sm=mp.mpc(s)
    q=mp.quad(lambda z: z**(-sm)*(1-z)**(-mp.mpf(7)/2)*mp.exp(-z/(1-z)),[0,0.01,0.1,0.3,0.5,0.7,0.8,0.9,0.95,1])
    mx=max(mx,abs(toc(f_fun(s))-q)/abs(q))
print("max rel. deviation  f(quadrature) vs Kummer form   :",mp.nstr(mx,3))
print("f(-1/2) =",toc(fmhalf()),"  f(1/2) =",toc(f_fun(0.5)))
# residues of M_I, M_II at s=n by contour integration of the function itself
def M(N,s,t): 
    s=C(s);t=C(t); return N(s,t)*(1-s).gamma()*(1-t).gamma()
from fractions import Fraction
def residue(N,n,t,m=48,rad=0.3):
    tot=acb(0)
    for k in range(m):
        th=acb(arb(2*k)/m).exp_pi_i()*fmpq(3,10)
        tot+=M(N,acb(n)+th,t)*th
    return tot/m
def poly_res(n,t):
    # exact residue polynomials re-derived: (t)_n/(n-1)! + eps c_n(t); c_n=[z^{n-1}](1-z)^{-t}Phi
    t=arb(t); p=arb(1)
    for k in range(n): p*=(t+k)
    for k in range(1,n): p/=k
    a=[arb(1)]
    for m in range(1,n): a.append(a[-1]*(t+m-1)/m)
    phi=[(arb((-1)**k)+arb(2)**(-(k+1)))/3 for k in range(n)]
    c=sum((a[k]*phi[n-1-k] for k in range(n)),arb(0))
    RI=p+EPS*c
    # kappa_n as Taylor coefficient of (1-z)^{-7/2}exp(-z/(1-z)) by Cauchy integral
    m=64*n; kap=acb(0)
    for k in range(m):
        z=acb(arb(2*k)/m).exp_pi_i()*fmpq(1,2)
        kap+=(1-z)**(-fmpq(7,2))*(-z/(1-z)).exp()*z**(-(n-1))
    kap=(kap/m).real
    RII=(n+fmpq(1,2))*(t+fmpq(1,2))*RI-DEL*kap
    return RI,RII,kap
ctx.prec=300
worst=0
for n in (1,2,3,7,12):
    for t in (0.6,1.7,3.3,7.45):
        RI,RII,k=poly_res(n,t)
        a=residue(NI,n,t); b=residue(NII,n,t)
        worst=max(worst,float((abs(a-RI)/abs(RI)).upper()),float((abs(b-RII)/abs(RII)).upper()))
print("max rel. deviation of Res_{s=n}M from the polynomials of Sec. 2.2 (n=1,2,3,7,12):",worst)
