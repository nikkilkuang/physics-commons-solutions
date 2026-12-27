"""Independently check the neutral STU cone equations for a varying Kähler metric."""
from fractions import Fraction
from math import isqrt

import mpmath as mp
import numpy as np
import sympy as sp


def hermitian_differentiation():
    v, h, m, l, V, H, b, k, eps = sp.symbols("v h m l V H b k eps", real=True)
    delta_metric = sp.Matrix([[v, m+sp.I*l], [m-sp.I*l, h]])
    test = sp.Matrix([[V, b+sp.I*k], [b-sp.I*k, H]])
    ident = sp.eye(2)
    horizontal = sp.diag(0, 1)
    inv = ident-eps*delta_metric
    # Differentiate the actual weak tensor density at a rank-one reference form.
    # In these endomorphisms the common factor 1/x of the reference is removed.
    def density(metric_inverse, volume, form):
        M = metric_inverse*form
        half_trace = sp.trace(M)/2
        stress = half_trace*(M-half_trace*ident)-M.det()*ident/6
        return volume*sp.trace(stress*metric_inverse*test)
    change = sp.diff(density(inv, 1+eps*sp.trace(delta_metric), horizontal), eps).subs(eps, 0)
    dot = m*b+l*k
    assert sp.expand(4*change-(v*H+h*V-2*dot-2*h*H)) == 0
    flux = sp.diff(density(ident, 1, horizontal+eps*delta_metric), eps).subs(eps, 0)
    assert sp.expand(2*flux-(-h*V+h*H+2*dot-v*(V+H)/3)) == 0

    n, z = sp.symbols("n z", real=True)
    dual = 1-n
    grav = n**4+(2*z-1)*n**2-3*z**2
    v_g, h_g = (n+1)**2, n+1-z
    maxwell = -(v_g-h_g)-(n*(n-1)-z)*h_g+n**2*(v_g+h_g)/3
    metric = v_g*(dual-z)+h_g*dual**2-2*(n+1)*dual*z-2*h_g*(dual-z)
    matter = (-(n-z)*dual**2+(n-z)*(dual-z)+2*n*dual*z
              -n**2*(dual**2+dual-z)/3)/2
    assert sp.expand(3*maxwell-grav) == 0
    assert sp.expand(metric+2*z**2) == 0
    assert sp.expand(6*matter+grav) == 0
    print("Full Hermitian density variations and radial adjoints give G/3, -G/6 and -L²/2.")


def coordinate_maxwell():
    # The Maxwell equation is evaluated at finite perturbed metric, before taking
    # its derivative. I and the rank-one representative D stay fixed.
    mp.mp.dps = 44
    a, b = mp.mpf(5)/17, mp.mpf(8)/17
    A, B = (a+b)/2, (a-b)/2
    def G(y):
        return (1-y*y)*(A+B*y)
    n = 3
    def u(y):
        return 1+2*y-3*y*y+y**4
    def L(fun, y):
        return -mp.diff(lambda v:G(v)*mp.diff(fun, v), y)
    # Coordinates split as (x,eta) and (psi,phi); the Hermitian form pairs the blocks.
    def base(x, y):
        J = mp.matrix([[1,y],[0,x]])
        N = mp.matrix([[1/x,0],[0,x/G(y)]])
        O = mp.matrix([[x,x*y],[x*y,x*(y*y+G(y))]])
        return J,N,O
    def ddc(fun, x, y):
        def coeff(i, z, w):
            p = z*mp.diff(lambda v:fun(v,w), z)
            return p if i == 0 else w*p+G(w)*mp.diff(lambda v:fun(z,v), w)
        return mp.matrix([[mp.diff(lambda v:coeff(j,v,y),x) for j in range(2)],
                          [mp.diff(lambda v:coeff(j,x,v),y) for j in range(2)]])
    potential = lambda x,y:x**(n+1)*u(y)
    magnetic = mp.matrix([[0,0],[0,1]])
    def parts(eps, x, y):
        J,N,O = base(x,y)
        JJ = J+eps*ddc(potential,x,y)
        # The two metric blocks of the Kähler deformation, with fixed I.
        NN,OO = JJ*(J**-1)*N, JJ.T*(J.T**-1)*O
        volume = mp.det(JJ)
        inverse_magnetic = JJ**-1*magnetic
        tr = inverse_magnetic[0,0]+inverse_magnetic[1,1]
        return NN,OO,volume,tr
    def row(eps, x, y):
        _,_,vol,_ = parts(eps,x,y)
        def grad_flux(i, z, w):
            NN,_,v,_=parts(eps,z,w)
            g = mp.matrix([mp.diff(lambda X:parts(eps,X,w)[3],z),
                           mp.diff(lambda Y:parts(eps,z,Y)[3],w)])
            return (v*NN**-1*g)[i]
        lap = (mp.diff(lambda z:grad_flux(0,z,y),x)
               +mp.diff(lambda w:grad_flux(1,x,w),y))/vol
        # On this cone Ric_0 is horizontal. Its wedge with the fixed D is zero.
        # The exact difference of the Ricci forms is -dd^c log(vol_eps/vol_0)/2.
        log_volume = lambda z,w:mp.log(parts(eps,z,w)[2]/z)
        d_Ric = -ddc(log_volume,x,y)/2
        return x**(2-n)*(lap-2*d_Ric[0,0]/(3*vol))
    largest=mp.mpf(0)
    for x,y in [(mp.mpf(2)/3,mp.mpf(1)/7),(mp.mpf(7)/8,-mp.mpf(2)/5)]:
        measured=mp.diff(lambda e:row(e,x,y),0)
        L2=L(lambda w:L(u,w),y)
        target=((n**4-n**2)*u(y)+2*n*n*L(u,y)-3*L2)/3
        largest=max(largest,abs(measured-target))
        assert abs(measured-target)<mp.mpf('1e-36')
    print("Independent finite-metric Maxwell differentiation on an unequal-spin cone, max error",
          mp.nstr(largest,5))


def schur_and_growth():
    c1,c2,beta,M=sp.symbols("c1 c2 beta M")
    c=sp.Matrix([c1,c2,-c1-c2])
    Pi=sp.eye(3)-sp.ones(3)/3
    S=Pi*sp.diag(*c)*Pi
    q=sum(v*v for v in c)
    h=sum(v**3 for v in c)
    assert all(sp.expand(v)==0 for v in S*S-q*Pi/6)
    assert sp.expand((c.T*S*c)[0]-h)==0
    assert sp.expand((c.T*(M*Pi-beta*S)*c)[0]-(q*M-beta*h))==0
    # M need not commute with G: compare an actual coupled matrix inverse with
    # the unpermuted Schur product. The real nonsymmetric H0 is a test matrix.
    n=2
    b=4*n*n
    L=np.diag([0,0.7,2.1,4.9])
    I=np.eye(len(L))
    smooth=np.array([[0.49,0.05,0,0],[0.05,0.49,0.06,0],
                     [0,0.06,0.49,0.07],[0,0,0.07,0.49]])
    M=(L-n*n*I)@(L-n*n*I)-n*n*smooth
    G=(n**4-n**2)*I+2*n*n*L-3*L@L
    H=L@L@L@L/48+np.triu(0.2*np.ones_like(L))
    basis=np.array([[1,-1,0],[1,1,-2]]).T/np.sqrt([2,6])
    q=-4
    for h in (-12,-200):
        charges=np.roots([1,0,-q/2,-h/3])
        c=basis.T@charges
        S=basis.T@np.diag(charges)@basis
        u=np.vstack([v*G for v in c])
        matter=np.kron(np.eye(2),M)+b*np.kron(S,I)
        direct=H-q/2*(L@L)+u.T@np.linalg.solve(matter,u)/18
        predicted=H-q/2*(L@L)+G@np.linalg.solve(M@M-b*b*q*I/6,q*M-b*h*I)@G/18
        assert np.linalg.norm(direct-predicted)<1e-9
    print("Exact species identities and two noncommuting Schur checks passed.")


def repeated_spin_orders():
    a=Fraction(1,2)
    w=Fraction(5,32)
    c=(1+2*a-2*w)/3
    disc=(1-a)**3*(1+3*a)/3-2*(1-a*a)*w*w-Fraction(8,3)*w**3-w**4
    assert c==Fraction(9,16) and disc>0 and 1-a-2*w>0
    x,y=3,1
    generated=[]
    for _ in range(3):
        x,y=17*x+48*y,6*x+17*y
        n,j=(x-3)//8,(y-1)//2
        assert x*x-8*y*y==1 and x==8*n+3 and y==2*j+1
        assert (a*j*(j+1)-n*n)**2==n*n*c
        generated.append((n,j))
    # Independent direct eigenvalue test, without the Pell iteration.
    measured=[]
    for n in range(1,500):
        for sign in (-1,1):
            angular=2*n*n+sign*Fraction(3,2)*n
            if angular.denominator!=1:
                continue
            square=int(1+4*angular)
            r=isqrt(square)
            if r*r==square and r%2==1:
                measured.append((n,(r-1)//2))
    assert measured==generated[:2]
    print("At a=b=1/2, w=5/32 the exact discriminant is",disc,
          "and three neutral exchange-odd modes have (n,j) =",generated)


if __name__=='__main__':
    hermitian_differentiation()
    coordinate_maxwell()
    schur_and_growth()
    repeated_spin_orders()
