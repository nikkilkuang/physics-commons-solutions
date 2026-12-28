"""Symbolic PROOF, in Q(w,x)[s,m,i]/(i^2+1), of the near-horizon linearisation of the Gaussian-null-coordinate equations for sections that are
NOT axisymmetric.  For u = r^s q(x) e^{i m phi}, q trace-free with respect to gamma, u11+i u12 = B^{-s} e^{-2i theta} y(x) e^{i m phi}:
 -2 B^{s+1} e^{2i theta} (S11+i S12) = (p0 y')' - (V_z+V_m) y + E s(s+1) y + i(2s+1)(2 w m/j) y ,   V_m = [m^2 B^2/j^2 + (2m/j)(B p0'-2 B' p0)]/p0  real,
S = first variation of the gamma-trace-free part of R_ab, h being eliminated by R_ra = 0.  u11+i u12 and u11-i u12 are treated as independent functions,
so the identity also shows that the operator is complex linear.  Only the formulas (R2), (R4) of solution.md are used, linearised here from scratch."""
import time
from sympy.polys.fields import field
from sympy.polys.rings import ring
from sympy import QQ
t0=time.time()
F0,w,x=field('w,x',QQ); A,s,m,im=ring('s,m,i',F0); Xp=F0.ring.gens[1]
def red(a):                                           # i^2=-1
    r=A(0)
    for (a1,a2,a3),c in a.terms(): r+=A({(a1,a2,a3%2):c*(-1)**(a3//2)})
    return r
fd=lambda f: F0.new(f.numer.diff(Xp)*f.denom-f.numer*f.denom.diff(Xp),f.denom**2)      # d/dx in Q(w,x)
def dx(a): return A({k:fd(c) for k,c in a.terms() if fd(c)!=0}) if a!=0 else A(0)
mul=lambda a,b: red(a*b)
z=w*w; lam=3*(1-z)/(3+z); q=lam*z/3; E=z-lam; j=(3+z)/(3-z); half=F0(QQ(1,2))
B=1+z*x*x; p0=(1-x*x)*(1+q*x*x); p=p0/B; dB=fd(B); dp0=fd(p0); lB=dB/B
class L:                                              # linear form in the jets (name,k), coefficients in A, times B^{-s} e^{i m phi}
    def __init__(o,c=None): o.c={k:v for k,v in (c or {}).items() if v!=0}
    def __add__(o,p_):
        r=dict(o.c)
        for k,v in p_.c.items(): r[k]=r.get(k,A(0))+v
        return L(r)
    def __neg__(o): return L({k:-v for k,v in o.c.items()})
    def __sub__(o,p_): return o+(-p_)
    def __mul__(o,a): a=A(a); return L({k:mul(v,a) for k,v in o.c.items()})
    def d(o,a):                                       # a=0: d/dx , a=1: d/dphi
        if a==1: return o*(im*m)
        r={}
        for (n,k),v in o.c.items(): r[n,k]=r.get((n,k),A(0))+dx(v)-v*s*lB; r[n,k+1]=r.get((n,k+1),A(0))+v
        return L(r)
def S0(it):
    r=L()
    for v in it: r=r+v
    return r
y,yt=L({('y',0):A(1)}),L({('yt',0):A(1)})
P=(1-z*x*x)/B-2*w*x/B*im; Pc=(1-z*x*x)/B+2*w*x/B*im   # e^{-2i theta}, theta=arctan(w x), and its conjugate
zeta,eta=y*P,yt*Pc; u11,u12=(zeta+eta)*half,(zeta-eta)*(-half*im)
R=range(2); O=F0(0)
g=[[1/p,O],[O,j*j*p]]; gi=[[p,O],[O,1/(j*j*p)]]
h=[-lB,-2*w*j*p/B]; hu=[gi[a][a]*h[a] for a in R]; h2=h[0]*hu[0]+h[1]*hu[1]
F=-E/B+4*z*p/(B*B); f=F-h2
u=[[u11*(1/p),u12*j],[u12*j,-(u11*(j*j*p))]]
D=lambda c,a: fd(c) if a==0 else O                    # derivatives of background functions
G=[[[sum((half*gi[c][e]*(D(g[e][a],b)+D(g[e][b],a)-D(g[a][b],e)) for e in R),O) for b in R] for a in R] for c in R]
cov1=lambda v: [[v[b].d(a)-S0(v[c]*G[c][a][b] for c in R) for b in R] for a in R]                             # nabla_a v_b
cu=[[[u[a][b].d(c)-S0(u[e][b]*G[e][c][a]+u[a][e]*G[e][c][b] for e in R) for b in R] for a in R] for c in R]  # nabla_c u_ab
jv=[-S0(cu[c][c][a]*gi[c][c] for c in R) for a in R]                                                          # variation of J = - div u  (R_ra=0, s != 0)
cj=cov1(jv)
dG=lambda a,b: S0((cu[a][b][c]+cu[b][a][c]-cu[c][a][b])*(half*hu[c]) for c in R)                             # h_c times the variation of Gamma^c_ab
ch=[[D(h[b],a)-sum((G[c][a][b]*h[c] for c in R),O) for b in R] for a in R]
divh=gi[0][0]*ch[0][0]+gi[1][1]*ch[1][1]; dh=[[D(h[b],a)-D(h[a],b) for b in R] for a in R]
um=lambda c,a: u[c][a]*gi[c][c]                                                                              # u^c_a
T=[[(cj[a][b]+cj[b][a])*half-dG(a,b)-(jv[a]*h[b]+jv[b]*h[a])*half+S0(cu[c][a][b]*hu[c] for c in R)*s+u[a][b]*(half*f*s*s+half*(f+divh)*s)
    +S0(um(c,a)*dh[b][c]+um(c,b)*dh[a][c] for c in R)*(half*s) for b in R] for a in R]
t00=divh-half*h2                                      # trace of nabla_(a h_b) - h_a h_b/2 for the background
tr=S0(T[a][a]*gi[a][a] for a in R)
S=[[T[a][b]-tr*(half*g[a][b])-u[a][b]*(half*t00) for b in R] for a in R]
print('near-horizon equation TF(nabla_(a h_b)-h_a h_b/2)=0 for the background:',all(half*(ch[a][b]+ch[b][a])-half*h[a]*h[b]-half*t00*g[a][b]==0 for a in R for b in R))
V=4-4*q-2*lam+2*q*x*x+4*(1+q)**2*x*x/p0; V1=2/j*(B*dp0-2*dB*p0)/p0; V2=B*B/(j*j)/p0; c=2*w/j
# u11-i u12 with e^{i m phi} is the complex conjugate of u11+i u12 with e^{-i m phi}: V_m -> V_{-m}, the term with i keeps its sign
def target(n,sg): return L({(n,2):A(p0),(n,1):A(dp0),(n,0):A(-V)-V2*m**2-sg*V1*m+E*(s**2+s)+c*im*m*(2*s+1)})
Z=(S[0][0]*p+S[0][1]*(im*(1/j)))*(Pc*(-2*B)); H=(S[0][0]*p-S[0][1]*(im*(1/j)))*(P*(-2*B))
for name,val,n,sg in (('S11+i S12',Z,'y',1),('S11-i S12',H,'yt',-1)):
    d=val-target(n,sg); print('mode formula for %s vanishes identically in Q(w,x)[s,m,i]:'%name,d.c=={}, '' if d.c=={} else {k:str(v)[:300] for k,v in d.c.items()})
from sympy import symbols, simplify, together
W,X,M_=symbols('w x m'); sub=lambda r: r.as_expr()
for x0,nm in ((1,2),(-1,-2)):                         # near x0: p0 ~ -x0*2(1+q)(x-x0) ; p0*(V_z+V_m) -> (1+q)^2 (m-nm)^2 , i.e. exponents +-|m-nm|/2
    val=simplify(sub(p0*V).subs(X,x0)+M_*sub(p0*V1).subs(X,x0)+M_**2*sub(p0*V2).subs(X,x0)-(1+sub(q))**2*(M_-nm)**2)
    print('exponents at x=%+d are +-|m%+d|/2:'%(x0,-nm),simplify(val)==0)
print('S is trace-free:',(S[0][0]*gi[0][0]+S[1][1]*gi[1][1]).c=={},' time %.0fs'%(time.time()-t0))
