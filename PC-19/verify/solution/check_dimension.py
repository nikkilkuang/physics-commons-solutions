"""Check the general (d,2) cap, cone barriers and critical transfer.

The independent numerical shooting integrates the two physical radii in
proper distance. The symbolic assertions and the interval driver have
distinct roles in the proofs.
"""
import math
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

x,y,c=sp.symbols('x y c',real=True)
d=sp.symbols('d',positive=True)
D=d+2; v=d+1; h=v/2; k=2/d
alpha=d/D; beta=2/D
F=(1+x)*(1-k*x); den=1+k*y*y
f=sp.Matrix([2*F*y,(v-k*y*y)*(c*y-x)])/den
simp=sp.factor
E=(1+x)/(1-k*x)  # exp(2w)
assert simp((1+E*k)**(-2)*(1+k)*2*E-2*alpha*F)==0
assert simp(-beta/(1+x)+alpha*k/(1-k*x)-k*x/F)==0
assert simp(k*x/F*f[0]+2*k*y/(v-k*y*y)*f[1]-2*k*c*y*y/den)==0
# Reconstruct physical radii and verify the sphere and normal Einstein equations.
# Here C=tanh(s), dt/ds=sqrt(1-C²)/(1+k y²).
def ds(expr):
    return sum(sp.diff(expr,z)*rhs for z,rhs in zip((x,y,c),(*f,1-c*c)))
a2=(d-1)*(1-c*c)/((v-k*y*y)*(1-k*x)); b2=(1-c*c)/((v-k*y*y)*(1+x))
# sqrt(1-c²) times the proper-distance logarithmic derivatives.
ka=simp(den*ds(a2)/(2*a2)); kb=simp(den*ds(b2)/(2*b2))
assert simp(ka-(-c+k*y))==0 and simp(kb-(-c-y))==0
for rate,curv in [(ka,(d-1)/a2),(kb,1/b2)]:
    assert simp(den*(ds(rate)+c*rate)+(d*ka+2*kb)*rate-(curv-D)*(1-c*c))==0
assert simp(d*(den*(ds(ka)+c*ka)+ka**2)+2*(den*(ds(kb)+c*kb)+kb**2)+D*(1-c*c))==0
# Verify all first and second derivatives used by the interval integrator.
Df=f.jacobian((x,y)); shape=(v-k*y*y)/den; diff=c*y-x
j=sp.Matrix([[2*(1-k-2*k*x)*y/den,2*F*(1-k*y*y)/den**2],[-shape,shape*c-2*k*(v+1)*y*diff/den**2]])
assert (Df-j).applyfunc(simp)==sp.zeros(2)
axx=-4*k*y/den; axy=2*(1-k-2*k*x)*(1-k*y*y)/den**2; ayy=-4*k*F*(3-k*y*y)*y/den**3
bxy=2*k*(v+1)*y/den**2; byy=2*k*(v+1)*(3*k*y*y-1)*diff/den**3-4*k*(v+1)*y*c/den**2
assert (sp.hessian(f[0],(x,y))-sp.Matrix([[axx,axy],[axy,ayy]])).applyfunc(simp)==sp.zeros(2)
assert (sp.hessian(f[1],(x,y))-sp.Matrix([[0,bxy],[bxy,byy]])).applyfunc(simp)==sp.zeros(2)
# Exact incoming barriers and both critical fundamental solutions.
wall=simp(den*(f[1]+2*f[0])).subs({y:-2*x,c:-1})
assert simp(wall-x*(v-8-8*(1-k)*x+4*k*x*x))==0
r=sp.symbols('r'); z1=4*x+2*y
critical=(den*(4*f[0]+2*f[1]+4*z1)).subs({c:-1,d:7,y:-r*x})
assert simp(critical+4*r*x*x*(10+(5*r*r-9*r-4)*x)/7)==0
assert sp.simplify(sp.diff(5*r*r-9*r-4,r,2))>0
assert max((5*r*r-9*r-4).subs(r,i) for i in (0,2))<0
P=(35*c**4-30*c*c+3)/8; B=-35*c**3/8+55*c/24
s=sp.symbols('s',real=True)
def prime(z):
    return sp.diff(z,s)+(1-c*c)*sp.diff(z,c)
Q=s*P+B
for z in [P,Q]:
    assert simp(prime(prime(z))+20*(1-c*c)*z)==0
assert simp(P*prime(Q)-prime(P)*Q)==1
# Exact bound by Bernstein coefficients on each of 32 rational subintervals.
def bernstein_bound(poly,limit):
    t=sp.symbols('t'); deg=sp.Poly(poly,c).degree()
    for i in range(32):
        coeff=sp.Poly(poly.subs(c,-1+(i+t)/32),t)
        for j in range(deg+1):
            val=sum(coeff.nth(m)*sp.binomial(j,m)/sp.binomial(deg,m) for m in range(j+1))
            assert abs(val)<=limit,(i,j,val)
for poly,limit in [(P,1),(prime(P),3),(B,3),(prime(B),4)]:
    bernstein_bound(poly,limit)
# The factorization and intertwining used in the nonoscillation argument.
jj=sp.symbols('j',real=True); g=sp.Function('g')(s)
L=lambda j,a: prime(a)+j*c*a
Lstar=lambda j,a: -prime(a)+j*c*a
H=lambda j,a: -prime(prime(a))-j*(j+1)*(1-c*c)*a
assert simp(Lstar(jj,L(jj,g))-jj**2*g-H(jj,g))==0
assert simp(H(jj-1,L(jj,g))-L(jj,H(jj,g)))==0
# A normalized sign witness for the slow solution in d=8. Write V in
# terms of c=tanh(s) and factor out (1-c²)^(3/4) before differentiating.
aam=sp.Rational(9,2); gm=sp.Rational(3,2)
slow_poly=12*c-32*c**3
weighted_prime=lambda poly: prime(poly)-gm*c*poly
assert simp(weighted_prime(weighted_prime(slow_poly))+(aam*(aam+1)*(1-c*c)-gm**2)*slow_poly)==0
assert slow_poly.subs(c,-1)>0 and weighted_prime(slow_poly).subs(c,0)==12
# v>=9: sqrt(h²-2v) in [h-3,h-2), with equality on the left only at v=9.
assert simp((h*h-2*v)-(h-3)**2-(v-9))==0
assert simp((h-2)**2-(h*h-2*v))==4
# Cap volume curl density, up to its positive x-dependent prefactor.
assert simp(sp.diff(y*(v-k*y*y)**(-D/2),y)*(v-k*y*y)**(D/2+1)-(v+(D-1)*k*y*y))==0
for index in range(2,7):
    assert index**(index+1)*(index+1)**index < 4*(index+2)**(index+1)*(index-1)**index
print('Physical reconstruction, all three Einstein equations, cap Jacobian and Hessians: exact.')
print('Incoming wedge, repeated-root flux, Legendre pair with Wronskian one, factorization and volume sign: exact.')


def physical_center(dim,p,volume=False):
    lam=(dim+2)*p*p  # unit initial b, distance measured in units p
    b2=(1-lam)/(2*(dim+1)); a3=-(lam+4*b2)/(6*dim)
    eps=1e-5
    def rhs(t,Y):
        a,ad,b,bd=Y
        return ad,(dim-1)*(1-ad*ad)/a-2*ad*bd/b-lam*a,bd,(1-bd*bd)/b-dim*ad*bd/a-lam*b
    def event(t,Y):
        a,ad,b,bd=Y
        return dim*ad*b+2*bd*a
    event.terminal=True;event.direction=-1
    sol=solve_ivp(rhs,(eps,math.pi/p),[eps+a3*eps**3,1+3*a3*eps**2,1+b2*eps**2,2*b2*eps],
                  events=event,method='DOP853',rtol=6e-13,atol=2e-15,dense_output=volume)
    assert sol.success and len(sol.y_events[0])==1
    if volume:
        end=sol.t_events[0][0]; omega=2*math.pi**((dim+1)/2)/math.gamma((dim+1)/2)
        density=lambda z: p*(p*sol.sol(z)[0])**dim
        half,quad_err=quad(density,eps,end,epsabs=2e-14,epsrel=3e-13,limit=150)
        half+=p**(dim+1)*eps**(dim+1)/(dim+1)
        assert quad_err<1e-11
        return 2*omega*(dim+2)**((dim+1)/2)*half
    a,ad,b,bd=sol.y_events[0][0]; E=a*a/((dim-1)*b*b)
    return (E-1)/(1+2*E/dim),dim/(dim+2)*(ad/a-bd/b)/p

brackets={3:[(.10,.105),(.020,.0225),(.0043,.0046)],4:[(.08,.083),(.015,.0165),(.0030,.0033)],
          5:[(.055,.060),(.009,.010),(.0015,.0016)],6:[(.032,.034),(.0029,.0031),(.00027,.00029)]}
for dim,bands in brackets.items():
    roots=[brentq(lambda p:physical_center(dim,p)[1],a,b,xtol=1e-13) for a,b in bands]
    rate=math.exp(-2*math.pi/math.sqrt((dim+1)*(7-dim)))
    assert abs(roots[2]/roots[1]-rate)<.001
    print('n',dim+1,'first three inhomogeneous pole radii (numerical)',*[f'{w:.10g}' for w in roots],
          'limiting ratio',f'{rate:.10g}')
    volumes=[physical_center(dim,p,volume=True) for p in roots[:2]]
    unit=2*math.pi**((dim+2)/2)/math.gamma((dim+2)/2)
    limit=(dim+2)**((dim+1)/2)*((dim-1)/(dim+1))**(dim/2)*unit
    assert volumes[0]>volumes[1] and volumes[1]>=limit*(1-1e-11)
    print('n',dim+1,'first two normalized volumes and limit (numerical)',*[f'{w:.12g}' for w in (*volumes,limit)])
for dim in [7,8,9,15]:
    val=physical_center(dim,0.015)[1]
    assert val<0
    print('n',dim+1,'physical y at p=.015 (numerical)',f'{val:.8g}')

# Fixed entry s=-log(8) for the distinct real roots. Angle ratios remain
# in [1,2] until this section, including at finite, nonzero pole radius.
B = sp.symbols('B', real=True)
ratio_rhs = ((v-k*B**2*x**2)*(1+c*B)+2*F*B**2)/(1+k*B**2*x**2)
observed = (-f[1]/x+y*f[0]/x**2).subs(y, -B*x)
assert simp(observed-ratio_rhs) == 0
upper_at_minus_one = simp((ratio_rhs*(1+k*B**2*x**2)).subs({c:-1,B:2}))
assert simp(upper_at_minus_one+v-8-8*(1-k)*x+4*k*x**2) == 0
aabs = sp.symbols('A', positive=True)
denF = (1-aabs)*(1+k*aabs)
assert simp(sp.diff(sp.log(aabs/denF),aabs)
            -(1+k*aabs**2)/(aabs*denF)) == 0
a0 = 4*d/((d+2)*(d-1))
assert simp((1+k)*a0-4/(d-1)) == 0

# Even critical solution in d=8, and the hypergeometric equation in general.
z = sp.symbols('z')
even8 = 1-9*z**2+3*z**4+z**6/5
odd8 = z-sp.Rational(5,3)*z**3
for q in (even8,odd8):
    assert simp((1+z*z)*sp.diff(q,z,2)-8*z*sp.diff(q,z)+18*q) == 0
tau = sp.symbols('tau')
Z = sp.Function('Z')
q = Z(-z**2)
hypergeom = (tau*(1-tau)*sp.diff(Z(tau),tau,2)
             +(sp.Rational(1,2)-(1-v/2)*tau)*sp.diff(Z(tau),tau)-v*Z(tau)/2)
assert simp((1+z*z)*sp.diff(q,z,2)-d*z*sp.diff(q,z)+2*v*q
            +4*hypergeom.subs(tau,-z**2)) == 0
# Independent variational integration of the bounded adjoint, in reverse
# distance theta=-s. Compare both input components with the Arb special function.
from flint import arb, ctx
ctx.prec=164
for index in range(8,25):
    vi=index+1
    def adjoint_rhs(t,Y):
        cc=math.tanh(t)
        return [Y[1],-vi*cc*Y[1]-vi*(3-cc*cc)*Y[0]]
    end=math.log(8)
    adj=solve_ivp(adjoint_rhs,(0,end),[1.,0.],method='DOP853',rtol=2e-12,atol=2e-15)
    assert adj.success
    pval,dpval=adj.y[:,-1]
    z0=-arb(63)/16; ch=arb(65)/16
    half=arb(vi)/2; gamma=(half**2-2*vi).sqrt()
    aa=(-half+gamma)/2; bb=(-half-gamma)/2
    normal=(-z0**2).hypgeom_2f1(aa,bb,arb(1)/2)/ch**vi
    der=-2*z0*ch*vi*(-z0**2).hypgeom_2f1(aa+1,bb+1,arb(3)/2)/ch**vi
    assert abs(float(normal)-pval)<1e-12
    assert abs(float(der)+dpval+vi*math.tanh(end)*pval)<2e-12
    for ptest,sgn in [(0.08,-1),(0.99/math.sqrt(vi+1),-1),(1.01/math.sqrt(vi+1),1)]:
        xx,yy=physical_center(index,ptest)
        kap=2/index
        energy=lambda a,b: -(2*math.log1p(a)+index*math.log1p(-kap*a))/(index+2)-math.log1p(-kap*b*b/vi)
        assert sgn*yy>0 and sgn*(energy(xx,yy)-energy(1/vi,0))>0
print('d=8,...,24: inward wedge, entrance amplitude, hypergeometric equation, numerical linear adjoint and independent physical cap signs checked.')
