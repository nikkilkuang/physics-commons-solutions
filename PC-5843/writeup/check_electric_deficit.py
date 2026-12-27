"""Independent tests of the coexact horizon bound and its equality cases."""

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.special import roots_legendre


def berger_spectrum():
    # Compute *d on arbitrary one-forms in left-invariant frames, retaining
    # their full dependence on the SU(2) matrix coefficients up to spin four.
    max_relative_error = 0.
    modes = 0
    for horizontal,vertical in ((1.,.24),(1.2,.85),(2.,2.),(.9,1.3),(.7,2.8)):
        alpha = vertical/horizontal**2
        D = 1/horizontal**2
        simple_bound = min(alpha,1/vertical)
        basic_positive = (np.sqrt(alpha*alpha+8*D)-alpha)/2
        least = np.inf
        for twice_j in range(9):
            j = twice_j/2
            weights = np.arange(twice_j+1)-j
            plus = np.diag(np.sqrt((j-weights[:-1])*(j+weights[:-1]+1)),-1)
            ops = [-1j*(plus+plus.T)/(2*horizontal),
                   -(plus-plus.T)/(2*horizontal), -1j*np.diag(weights)/vertical]
            e1,e2,e3 = ops
            eye = np.eye(twice_j+1)
            curl = np.block([[-eye/vertical,-e3,e2],
                             [e3,-eye/vertical,-e1],
                             [-e2,e1,-alpha*eye]])
            assert np.linalg.norm(curl-curl.conj().T) < 1e-13
            evals = np.linalg.eigvalsh(curl)
            nonzero = abs(evals[abs(evals)>1e-10])
            least = min(least,min(nonzero))
            if twice_j == 2:
                assert np.min(abs(evals-basic_positive)) < 2e-13
            modes += len(evals)
        max_relative_error = max(max_relative_error,abs(least/simple_bound-1))
        if vertical > horizontal:
            assert basic_positive < alpha
    assert max_relative_error < 2e-13
    print("Five Berger metrics, full one-form blocks through spin four:",modes,
          "eigenvalues, largest relative first-frequency error",f"{max_relative_error:.7g}")


def sphere_matrix():
    t = sp.Symbol("t",positive=True)
    metric = sp.diag(1,1,t**2)
    g = metric.inv()
    density = sp.sqrt(metric.det())
    assert [sp.simplify(density*g[i,i]) for i in range(3)] == [t,t,1/t]
    assert [sp.simplify(density*g[i,i]*g[j,j]) for i,j in ((0,1),(0,2),(1,2))] == [t,1/t,1/t]
    alpha,mu,b = sp.symbols('alpha mu b',positive=True)
    matrix = sp.Matrix([[-alpha,-sp.sqrt(mu)],[-sp.sqrt(mu),0]])
    assert sp.expand(matrix.charpoly(b).as_expr().subs(sp.Symbol('b'),b)
                     - (b*b+alpha*b-mu))==0
    mu0 = sp.symbols("K",positive=True)
    # The switch of the basic positive root through alpha is at mu=2*alpha^2.
    assert sp.expand((b*b+alpha*b-2*mu0).subs(b,alpha)-2*(alpha**2-mu0))==0


def collapsing_models():
    length,q = sp.symbols("ell q",positive=True)
    charges = (8*q,8*q,q)
    pair = sum(charges[i]*charges[(i+1)%3] for i in range(3))
    product = sp.prod(charges)
    determinant = 4*product*(sum(charges)+length**2)-pair**2
    assert sp.expand(determinant-256*q**3*(length**2-8*q)) == 0
    assert [sp.simplify(product**sp.Rational(1,3)/c) for c in charges] == [
        sp.Rational(1,2),sp.Rational(1,2),4]
    D = 4/product**sp.Rational(1,3)
    electric_sq = D-8/length**2
    assert sp.factor(electric_sq-1/q+8/length**2) == 0
    # The published area and the volume in the invariant frame, both squared.
    assert sp.simplify((2*sp.pi**2)**2*determinant/(4*length**2)
                       -(16*sp.pi**2*q**2)**2*electric_sq) == 0
    # Recover the electric field from a unit-energy ingoing geodesic,
    # using the horizon data of the original cohomogeneity-one metric.
    for fraction in (sp.Rational(1,2),sp.Rational(9,10),sp.Rational(99,100)):
        Q = fraction/8
        # In (19)-(21), h_i=mu_i/4 for the physical radial scale.
        hs = [2*Q,2*Q,Q/4]
        S,P,B = sum(hs),sum(hs[i]*hs[(i+1)%3] for i in range(3)),sp.prod(hs)
        D0 = (1+4*S)*B-P**2
        # f=x/H^(1/3), dx/d(lambda)=sqrt(D0)/B^(1/3) at the cut.
        measured_sq = D0/B**sp.Rational(4,3)
        assert sp.simplify(measured_sq-(1/Q-8)) == 0
    print("Fixed horizon scalars (1/2,1/2,4), regularity interval, area and",
          "degeneration of the normalized electric coefficient checked exactly.")


def varying_horizon():
    mp.mp.dps = 55
    roots = tuple(map(mp.mpf,(5,6,7)))
    x1,x2,x3 = roots
    charges = (mp.mpf(1),mp.sqrt(2),-1-mp.sqrt(2))
    m = 4*sum(roots)
    x0 = (x1*x2+x1*x3+x2*x3-sum(charges[i]*charges[(i+1)%3] for i in range(3)))/(m/2)
    H = lambda x: mp.fprod(x+b for b in charges)
    sigma = lambda x: mp.root(H(x),3)
    ke = mp.sqrt(m*(H(x1)-m*(x1-x0)**2/4))
    electric = lambda x: ke/sigma(x)**2
    M = electric(x1)
    def orbit_metric(x):
        t=x-x0
        return mp.matrix([[m*H(x)-ke**2,-ke*t],[-ke*t,4*H(x)/m-t*t]])/sigma(x)**2
    def fields(x):
        s = sigma(x)
        a = s*s
        E = 4*mp.fprod(x-r for r in roots)/s
        G = orbit_metric(x)
        geom = mp.matrix(3)
        geom[0,0]=1/E
        geom[1:3,1:3]=G
        Z=mp.matrix([-E/(2*s),(x-x0)/(2*s*s),-ke/(2*s*s)])
        q=mp.matrix([0,1/s,0])
        hsv=mp.matrix([-E*mp.diff(sigma,x)/s,1/s,0])
        Phi = s*sum(1/(x+b) for b in charges)/3
        Xi=hsv-6*Phi*Z
        norm=lambda V,W:(V.T*geom*W)[0]
        assert abs(norm(Z,Z)-1)<mp.mpf("1e-46")
        dalpha2=E*mp.diff(electric,x)**2
        # Differentiate the covariant angular entries of h in the original
        # metric, rather than taking the norm of the spinor right hand side.
        dh=mp.matrix([mp.diff(lambda r:orbit_metric(r)[0,i]/sigma(r),x) for i in range(2)])
        dh2=E*(dh.T*(G**-1)*dh)[0]
        return mp.matrix([3*a*Phi,a*norm(q,Z),a*a,norm(q,q),norm(Xi,Xi),
                          (M*M-electric(x)**2)*norm(Xi,Xi),dalpha2,dh2])
    def quadrature(count):
        # These nodes are independent of the angular coframe and the Hodge split.
        nodes,weights=roots_legendre(count)
        return sum((mp.mpf(w)*(x2-x1)/2*fields((x1+x2+(x2-x1)*mp.mpf(v))/2)
                    for v,w in zip(nodes,weights)),mp.matrix(8,1))
    worst=0.
    for count in (28,52):
        integral,proj,asq,qsq,xi,slack,grad,curl = quadrature(count)
        rayleigh=mp.mpf("0.37")  # The algebraic defect splits for any trial value.
        split=(rayleigh*proj**2/asq+grad+slack+(curl-rayleigh*qsq)
               +rayleigh*(qsq-proj**2/asq))
        worst=max(worst,float(abs(proj/integral-1)),float(abs(split/(M*M*xi)-1)))
    assert worst < 2e-13 and grad>0
    print("Original varying-moduli metric, integrated drift and electric deficit:",
          "maximum relative discrepancy",f"{worst:.8g}",
          "strict radial-electric gradient contribution",mp.nstr(grad,10))


if __name__ == "__main__":
    sphere_matrix()
    berger_spectrum()
    collapsing_models()
    varying_horizon()
