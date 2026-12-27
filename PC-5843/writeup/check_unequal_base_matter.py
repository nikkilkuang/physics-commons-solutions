"""Checks for the joint angular equations on an unequal-spin KLR cone."""

import itertools

import mpmath as mp
import numpy as np
import sympy as sp
from numpy.polynomial import legendre
from scipy.linalg import eigh_tridiagonal


def algebra():
    y = sp.symbols("y")
    lam, P = sp.symbols("lam P", nonzero=True)
    G = sp.Function("G")(y)
    V = sp.Function("V")(y)
    u,v = sp.symbols("u v")
    # Propagate an arbitrary local eigenfunction by Lu=lambda*u.
    def derivative(h):
        return sp.diff(h,y)+v*sp.diff(h,u)+((V-lam)*u-G.diff(y)*v)/G*sp.diff(h,v)
    def angular(h):
        return -derivative(G*derivative(h))+V*h
    h=y*u
    result=angular(angular(h))+2*P*angular(h)-(lam**2+2*P*lam)*h
    coefficient=2*G*(G.diff(y,2)-2*(lam+P))
    scalar=2*(G*V).diff(y)-(4*lam+2*P)*G.diff(y)+(G*G.diff(y,2)).diff(y)
    assert sp.simplify(result-coefficient*v-scalar*u)==0

    A,B,q,p,rho=sp.symbols("A B q p rho",nonzero=True)
    cubic=(1-y*y)*(A+B*y)
    C=(1-cubic.diff(y,2))/3
    H=((lam+P)**2-q*q)/P+C
    fd=2*cubic*(cubic.diff(y,2)-2*(lam+P))
    bd=(2*((p-y*q)**2).diff(y)-(4*lam+2*P)*cubic.diff(y)
        +(cubic*cubic.diff(y,2)).diff(y)+P*(H**2-rho**2)/C.diff(y))
    assert sp.Poly(fd,y).LC()==12*B**2
    assert sp.Poly(bd,y).LC()==24*B**2
    residues=[sp.cancel((p-q*r)/cubic.diff(y).subs(y,r)) for r in [-1,1,-A/B]]
    assert sp.factor(sum(residues))==0
    d,h,k=sp.symbols("d h k")
    matrix=sp.Matrix([[H+d,k],[k,H-d]])
    assert sp.simplify(matrix.det()-(H**2-d**2-k**2))==0
    # The condition that c be an eigenvector is a Vandermonde factor.
    c=sp.Matrix([d,h,-d-h])
    e=sp.Matrix([c[1]-c[2],c[2]-c[0],c[0]-c[1]])
    off=(c.T*sp.diag(*c)*e)[0]
    assert sp.factor(off+sp.prod(c[j]-c[i] for i,j in itertools.combinations(range(3),2)))==0
    print("Full differential commutator, species coupling, and all four residue identities agree symbolically.")


def charged_control():
    mp.mp.dps=45
    a,b=mp.mpf(1)/3,mp.mpf(1)/4
    A,B=(a+b)/2,(a-b)/2
    q,p,lam,P=map(mp.mpf,(2,0,2,3))
    rho=mp.mpf(1)/9
    def G(y): return (1-y*y)*(A+B*y)
    def V(y): return (p-y*q)**2/G(y)
    def C(y): return (1+2*A+6*B*y)/3
    def eigen(y): return (1+y)**4*(1-y)**3*(1+y/7)**(-7)
    def angular(fn,y): return -mp.diff(lambda u:G(u)*mp.diff(fn,u),y)+V(y)*fn(y)
    def H(y): return ((lam+P)**2-q*q)/P+C(y)
    # The charge-plane matrix with zero diagonal traceless part is sufficient
    # for this comparison; its square is rho^2. The operator identity only
    # needs an angular eigenfunction, independently of physical angle drift.
    def secondary(y): return H(y)*eigen(y)
    def diffrow(y):
        return (angular(lambda u:angular(secondary,u),y)+2*P*angular(secondary,y)
                +(P*P-q*q+P*C(y))*secondary(y)-P*rho**2*eigen(y))
    def reduced(y):
        f=2*G(y)*(mp.diff(G,y,2)-2*(lam+P))
        d=(2*mp.diff(lambda x:(p-x*q)**2,y)-(4*lam+2*P)*mp.diff(G,y)
           +mp.diff(lambda x:G(x)*mp.diff(G,x,2),y)+P*(H(y)**2-rho**2)/(2*B))
        return 2*B*(f*mp.diff(eigen,y)+d*eigen(y))
    values=[mp.mpf(s) for s in ["-.8","-.171",".29",".8"]]
    error=max(abs(diffrow(y)-reduced(y)) for y in values)
    signal=max(abs(diffrow(y)) for y in values)
    assert error < mp.mpf("1e-38") and signal>1
    # At P=0 a logarithmic potential has vertical 2qY, horizontal Y.
    e=lambda t,y: mp.exp(q*t)*t*eigen(y)
    for y in values:
        at=mp.diff(lambda t:e(t,y),0,2)-q*q*e(0,y)
        horizontal=mp.diff(lambda t:e(t,y),0)-angular(lambda v:e(0,v),y)
        assert abs(at-2*q*horizontal)<mp.mpf("1e-40")
    mass=mp.quad(lambda u:eigen(u)**2,[-1,0,1])
    energy=mp.quad(lambda u:G(u)*mp.diff(eigen,u)**2+V(u)*eigen(u)**2,[-1,0,1])
    assert abs(energy/mass-q)<mp.mpf("1e-40")
    print(f"Direct fourth-order row error {float(error):.3g}, residual magnitude {float(signal):.8g}.")
    print(f"Critical charged mode: angular energy/mass {float(energy/mass):.8g}, vertical/horizontal ratio {2*int(q)}.")


def mixed_resonance(size):
    # Tune the cubic so the two allowed neutral eigenvalues coexist.
    A,B=.9,.1
    l=np.arange(1,size+1,dtype=float)
    off=B*l[:-1]*(l[:-1]+1)*(l[:-1]+2)/np.sqrt((2*l[:-1]+1)*(2*l[:-1]+3))
    eig,vectors=eigh_tridiagonal(A*l*(l+1),off,select="i",select_range=(0,0))
    scale=(2/3)/eig[0]
    A*=scale
    B*=scale
    y,weights=legendre.leggauss(90)
    coeff=np.r_[0.,vectors[:,0]*np.sqrt((2*l+1)/2)]
    if coeff[1]<0: coeff=-coeff
    fields=[(np.ones_like(y),np.zeros_like(y),0.),
            (legendre.legval(y,coeff),legendre.legval(y,legendre.legder(coeff)),2/3)]
    P=-1.; rho=.13
    G=(1-y*y)*(A+B*y)
    dG=B-2*A*y-3*B*y*y
    ddG=-2*A-6*B*y
    C=(1-ddG)/3
    columns=[]
    for field,derivative,lam in fields:
        H=(lam+P)**2/P+C
        F=2*G*(ddG-2*(lam+P))
        D=-(4*lam+2*P)*dG+dG*ddG-6*B*G+P*(H*H-rho*rho)/(2*B)
        columns.append(np.sqrt(weights)*(F*derivative+D*field))
    singular=np.linalg.svd(np.column_stack(columns),compute_uv=False)
    return scale, singular[-1]


def matched_radial_coordinate():
    x,Q,D=sp.symbols("x Q D",positive=True)
    norm=(x*(1+D*x))*sp.diff(sp.log(Q/x),x)**2
    assert sp.simplify(1/(norm-D)-x)==0
    lam,F,B=sp.symbols("lam F B",positive=True)
    # Angle-dependent radial markings are allowed. Taking the norm of the
    # full logarithmic gradient instead of its vertical projection fails.
    A=sp.Rational(2,5)
    slope=sp.Rational(1,13)
    g=(1-lam**2)*(A+slope*lam)
    Qy=1-A-3*slope*lam
    whole=norm+g*sp.diff(sp.log(Qy),lam)**2/x
    point={x:sp.Rational(1,4),lam:sp.Rational(1,5),D:4}
    wrong=sp.factor((1/(whole-D)-x).subs(point))
    assert wrong != 0
    print(f"Intrinsic radial recovery checked; omitting the vertical projection gives error {wrong}.")


if __name__=="__main__":
    algebra()
    charged_control()
    first,coarse=mixed_resonance(18)
    second,fine=mixed_resonance(36)
    assert abs(first-second)<1e-12 and abs(coarse-fine)<1e-10 and fine>.1
    print(f"Neutral two-eigenvalue control: scale {second:.12f}, smallest two-column singular value {fine:.9f}.")
    matched_radial_coordinate()
