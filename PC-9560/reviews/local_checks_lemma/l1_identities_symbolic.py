"""Independent symbolic check of the pointwise identities of Lemma 4.5 (referee script).
Flow coordinates: away from zeros of grad v take (v,h), h constant along gradient lines. Then g = dv^2/t^2 + M^2 dh^2 with t = |grad v|, and
(L2) says exactly  d/dv[(eps^2+t^2) t M] = 0,  i.e. M = c(h)/((eps^2+t^2) t).  So t(v,h) > 0 and c(h) > 0 are ARBITRARY functions and every solution
without critical points has this form.  All identities are therefore checked for arbitrary functions, not at random jets."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[k]='1'
import sympy as sp, sys
v,h=sp.symbols('v h',real=True); eps=sp.symbols('epsilon',positive=True); p=sp.symbols('p',positive=True)
t=sp.Function('t',positive=True)(v,h); c=sp.Function('c',positive=True)(h); P=sp.Function('P')      # P = phi_0
ok=True
def rep(e,s):
    global ok
    z=sp.simplify(sp.expand(e.doit()) if hasattr(e,'doit') else e); good=(z==0); ok&=good; print(('ok   ' if good else 'FAIL ')+s+('' if good else '   residual: '+str(z)[:300]))
# general p: integrand (eps^2+|Dv|^2)^(p/2) -> equation div((eps^2+t^2)^((p-2)/2) Dv) = 0
def run(pval,label):
    q=(pval-2)/sp.Integer(2)
    M=c/((eps**2+t**2)**q*t); E=1/t                       # metric E^2 dv^2 + M^2 dh^2
    sg=E*M
    # frame e1 = nu = d_v/E, e2 = d_h/M ; vector fields stored by frame components
    div=lambda X:(sp.diff(M*X[0],v)+sp.diff(E*X[1],h))/sg
    grad=lambda f:(sp.diff(f,v)/E,sp.diff(f,h)/M)
    dot=lambda a,b:a[0]*b[0]+a[1]*b[1]
    K=-(sp.diff(sp.diff(M,v)/E,v)+sp.diff(sp.diff(E,h)/M,h))/sg
    # equation
    F=(eps**2+t**2)**q
    rep(div((F*t,0)),f'{label}: (L2) holds in flow coordinates')
    # connection: nabla_{e1} e1 = -(E_h/(E M)) e2 ,  div e1 = M_v/(E M)
    a=-sp.diff(E,h)/(E*M); d=sp.diff(M,v)/(E*M)
    Z=(-d,a)
    rep(div(Z)-K,f'{label}: div(D_nu nu - nu div nu) = K')
    om=t**2/(eps**2+t**2); m=1+(pval-2)*om
    gt=grad(t); dnt=gt[0]; perp=gt[1]
    rep(t*d+m*dnt,f'{label}: t div nu + m d_nu t = 0')
    rep(a-perp/t,f'{label}: D_nu nu = (grad^perp t)/t')
    omp=2*eps**2*t/(eps**2+t**2)**2; s=sp.symbols('s')
    rep(omp-sp.diff(s**2/(eps**2+s**2),s).subs(s,t),f'{label}: omega\' formula'); rep(t*omp-2*om*(1-om),f'{label}: t omega\' = 2 omega (1-omega)')
    psi=lambda x:P(x)**2
    p1=sp.diff(psi(v),v); p2=sp.diff(psi(v),v,2); f1=sp.diff(P(v),v)
    phi=P(v)*t/sp.sqrt(eps**2+t**2)
    pp=(pval-1)/(pval-2)
    gphi=grad(phi)
    lhs=dot(gphi,gphi)+K*phi**2
    rhs=div((phi**2*Z[0],phi**2*Z[1]))+pp*div((om*p1*t,0))+om*t**2*(f1**2-pp*p2)-pp*p1*omp*t*dnt-psi(v)*omp/t*(dnt**2*(m-(1-om)/2)+perp**2*(1+om)/2)
    rep(lhs-rhs,f'{label}: identity (L3) for arbitrary t(v,h), c(h), phi_0')
    # boundary values.  Dirichlet v = v0 (domain v > v0): outer conormal n = -e1, k_g = <D_tau n, tau> = -(div e1) ; Neumann h = h1 (domain h<h1): n = e2, k_g = div e2
    kD=-d; ZnD=-Z[0]; rep(ZnD+kD,f'{label}: <Z,n> = -k_g on the Dirichlet part')
    kN=sp.diff(E,h)/(E*M); ZnN=Z[1]; rep(ZnN+kN,f'{label}: <Z,n> = -k_g on the Neumann part')
run(sp.Integer(4),'p=4')
run(sp.Integer(3),'p=3')
# the sign convention k_g = <D_tau n,tau>: unit disc has k_g = +1. in polar coordinates E=1, M=r, n = e_r: div e_r = 1/r -> +1. (used above as k = div of the unit normal field n)
r=sp.symbols('r',positive=True); rep(sp.diff(r,r)/r-1/r,'convention: k_g = div n = 1/r for the disc of radius r')
# Lipschitz form of phi^2 Z:   omega Z = (1/2 grad|grad v|^2 - Lap v grad v)/(eps^2+t^2)
M=c/((eps**2+t**2)*t); E=1/t
gradt2=(sp.diff(t**2,v)/E,sp.diff(t**2,h)/M); lap=sp.diff(M*t,v)/(E*M); d=sp.diff(M,v)/(E*M); a=-sp.diff(E,h)/(E*M)
rep(t**2*(-d)-(gradt2[0]/2-lap*t),'t^2 Z = (1/2) grad |grad v|^2 - Lap v grad v   (nu component)')
rep(t**2*a-gradt2[1]/2,'t^2 Z = (1/2) grad |grad v|^2 - Lap v grad v   (orthogonal component)')
# maximum of phi0'^2-(3/2)psi''
z,R=sp.symbols('z R',positive=True); f0=sp.cos(sp.pi*z/(2*R)); e=sp.diff(f0,z)**2-sp.Rational(3,2)*sp.diff(f0**2,z,2)
rep(sp.expand_trig(e-(sp.pi**2/R**2)*(sp.Rational(3,4)-sp.Rational(5,4)*sp.sin(sp.pi*z/(2*R))**2)).rewrite(sp.exp),"phi0'^2-(3/2)psi'' = (pi^2/R^2)(3/4-(5/4) sin^2)")
print('3 pi^2/4 =',sp.N(3*sp.pi**2/4,10),' < 7.41 < 8;  slack for delta, eps: factor',sp.N(8/(3*sp.pi**2/4),6))
# the elementary estimate  (3/2) psi' w' t x <= (1/2) psi (w'/t) x^2 + (9/8)(psi'^2/psi) w' t^3  and  w' t^3 = 2 eps^2 omega^2
tt=sp.symbols('T',positive=True); w_=tt**2/(eps**2+tt**2); wp=sp.diff(w_,tt); rep(wp*tt**3-2*eps**2*w_**2,"omega' t^3 = 2 eps^2 omega^2")
print('ALL OK' if ok else 'SOME FAILED'); sys.exit(0 if ok else 1)
