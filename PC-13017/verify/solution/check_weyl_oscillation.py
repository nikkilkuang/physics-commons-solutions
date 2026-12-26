"""Verify the sharp Weyl norm oscillation proof and the complete examples."""
from itertools import combinations
from math import comb

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.linalg import null_space


def critical_quadratic():
    r, y, x, h = sp.symbols('r y x h', positive=True)
    s = r**2
    I = (3+s)/2
    K = (9-s)*y-3*(1-s)
    P = (5*s-45)*y**2 + (-3*s**2-4*s+63)*y + 7*s**2+11*s-18
    u = (1-y+(s+3*y)/r)*h/2
    v = (1-y-(s+3*y)/r)*h/2
    D = u**2+v**2+(u+v)**2+2*(x**2+(x+u)**2+(x-v)**2)
    jet = (4*((x+u)**2/(3+r)+(x-v)**2/(3-r))-(1-y)*D/I
           +(1-y)*(1+y+2*(3+s)*y/s)*h**2)
    A, B, C = sp.Poly(jet, x).all_coeffs()
    assert sp.factor(A-12*K/((9-s)*(3+s))) == 0
    assert sp.factor(C-B**2/(4*A)-h**2*y*(1-y)*P/(s*K)) == 0
    reaction = 3-s-(1-y)*9*(1-s)/(3+s)
    assert sp.factor(reaction-(s*(9-s)+9*y*(1-s))/(3+s)) == 0
    assert sp.factor(P.subs(y, 1)-4*s*(3+s)) == 0
    assert sp.factor(P.subs(y, 9*(1-s)/20)-(1-s)*(99+106*s-189*s*s)/80) == 0
    print("Squared first-derivative form, its leading coefficient, the positive reaction, and both endpoint signs agree exactly.")


def width_certificate():
    t, s, d = sp.symbols('t s d', positive=True)
    c = sp.Rational(9,20)
    width = (3*sp.log((3+s)/(3+t))+d*sp.log((s-d)/(t-d)))/(2*(3+d))
    assert sp.factor(sp.diff(width,s)-s/(2*(3+s)*(s-d))) == 0
    assert width.subs(s,t) == 0
    D = t*(1-c+c*t)
    assert sp.factor((1-D)/(t-D)-(1+1/(c*t))) == 0
    X = sp.Rational(3,4)*(1+1/(c*t))
    z = sp.factor((X-1)/(X+1))
    assert sp.factor(z-(20-3*t)/(20+21*t)) == 0
    A = (1-c+c*t)*sp.log(X)
    expected = (1-c+c*(1-2*c)*t)/(t**2*(1+c*t)**2)
    assert sp.factor(sp.diff(A,t,2)-expected) == 0
    assert sp.factor(c-1/(1+c)) < -sp.Rational(1,6)
    assert X.subs(t,1)/(sp.Rational(4,3)**3) == sp.Rational(261,256)
    print("The comparison width follows from a convex elementary logarithm and the exact endpoint ratio 261/256.")
    lower = 2*(1-c+c*t)*(z+z**3/3+z**5/5) - (1-t/6+t**2/27)
    poly = sp.Poly(sp.cancel(1350*(20+21*t)**5*lower), t)
    n = poly.degree()
    beta = [sum(poly.nth(j)*sp.Rational(comb(i,j),comb(n,j)) for j in range(i+1))
            for i in range(n+1)]
    assert min(beta) == 1770994205 and n == 7
    print("The degree-seven width certificate has minimum Bernstein coefficient 1770994205 in the stated normalization.")
    for u in np.r_[np.geomspace(1e-5, .1, 18), np.linspace(.11, .9999, 32)]:
        c0 = float(c)
        d0 = u*(1-c0+c0*u)
        val = quad(lambda x: x/(2*(3+x)*(x-d0)), u, 1,
                   epsabs=2e-13, epsrel=2e-13)[0]
        form = (3*np.log(4/(3+u))+d0*np.log1p(1/(c0*u)))/(2*(3+d0))
        assert abs(val-form) < 5e-13 and val > np.log(4/3)/2
    print("Direct integration at 50 starting values confirms the width formula. The limiting norm ratio is "
          +mp.nstr(2/mp.sqrt(3), 27)+".")


def independent_jets():
    """Use all twenty tensor entries and eigenvalue differences along tangent jets."""
    basis = [np.diag([1.,-1.,0.])/np.sqrt(2), np.diag([1.,1.,-2.])/np.sqrt(6)]
    for i, j in combinations(range(3),2):
        m = np.zeros((3,3))
        m[i,j] = m[j,i] = 1/np.sqrt(2)
        basis.append(m)
    basis = np.array(basis)
    j1 = np.array([[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]])
    j2 = np.array([[0,0,-1,0],[0,0,0,1],[1,0,0,0],[0,-1,0,0]])
    bianchi = np.einsum('iac,kij->jack', np.array([j1,j2,j1@j2]), basis).reshape(12,20)
    rng = np.random.default_rng(13017)
    for idx in range(60):
        t = rng.uniform(.006,.96)
        s = t+(1-t)*rng.uniform(.01,.99)
        r = np.sqrt(s)
        d = t*(.55+.45*t)
        y = 1-d/s
        W = np.diag([(1+r)/2,(1-r)/2,-1])
        I = np.trace(W@W)
        dlogN = np.einsum('ij,kji->k',W,basis)/I
        dlogL = -basis[:,2,2]
        constraints = np.vstack([bianchi, np.kron(np.eye(4), dlogL-(1-y)*dlogN)])
        kernel = null_space(constraints)
        assert kernel.shape == (20,8)
        # Independently compute the quadratic as a Hessian of a spectral scalar
        # in the five-dimensional matrix space on four tangent directions.
        def observable(A):
            eig = mp.eigsy(A,eigvals_only=True)
            bottom = -eig[0]
            norm2 = sum(x*x for x in eig)
            shape = 2*norm2/bottom**2-3
            return mp.log(bottom) + dm/(2*(3+dm))*mp.log((3+shape)/(shape-dm))

        dm = mp.mpf(d)
        if idx < 12:
            base = mp.matrix(W.tolist())
            square = base*base
            R = -6*square+2*sum(square[i,i] for i in range(3))*mp.eye(3)
            jets = np.einsum('ik,kab->iab', (kernel@rng.normal(size=8)).reshape(4,5),basis)
            distance = mp.mpf('1e-10')
            lap = mp.mpf(0)
            for jet in jets:
                j = mp.matrix(jet.tolist())
                lap += (observable(base+distance*j+distance**2*R/8)
                        +observable(base-distance*j+distance**2*R/8)-2*observable(base))/distance**2
            react = (s*(9-s)+9*y*(1-s))/(3+s)
            assert float(y*lap) > react-2e-10

        # The restricted matrix computed before eliminating the critical
        # constraints checks all possible tangent derivatives, including dw=0.
        normal = 4*(np.outer(basis[:,0,2], basis[:,0,2])/(3+r)
                    +np.outer(basis[:,1,2], basis[:,1,2])/(3-r))
        full = normal - (1-y)*np.eye(5)/I
        full += (1-y)*(1+y+2*(3+s)*y/s)*np.outer(dlogN,dlogN)
        projected = kernel.T@np.kron(np.eye(4),full)@kernel
        assert np.linalg.eigvalsh(projected)[0] > 0
    print("Twelve high-precision eigenvalue Laplacians and 60 independent full Bianchi-kernel tests confirm the contact sign.")


def ring_model():
    rho, z, K = sp.symbols('rho z K', positive=True)
    q = rho**2-1
    f = -q/2+sp.Rational(3,16)*q**2+(K-sp.Rational(9,2))*q**3/48
    assert [sp.diff(f,rho,j).subs(rho,1).expand() for j in [1,2,3]] == [-1,sp.Rational(1,2),K]
    p = 0
    term = f
    for j in range(4):
        p += (-1)**j*z**(2*j)*term/sp.factorial(2*j)
        term = sp.cancel(sp.diff(term,rho,2)+sp.diff(term,rho)/rho)
    assert term == 0
    assert sp.simplify(sp.diff(p,rho,2)+sp.diff(p,rho)/rho+sp.diff(p,z,2)) == 0
    x, y, h = sp.symbols('x y h')
    entries = [sp.diff(p,rho,2), sp.diff(p,rho,z), sp.diff(p,z,2), sp.diff(p,rho)/rho]
    expected = [sp.Rational(1,2)+x, -y, sp.Rational(1,2)-x, -1]
    for val, ref in zip(entries,expected):
        expanded = sp.cancel(val.subs({rho:1+h*x,z:h*y,K:1/h})-ref)
        assert sp.factor(expanded.subs(h,0)) == 0
    limit = sp.Matrix([[expected[0],expected[1],0],[expected[1],expected[2],0],[0,0,-1]])
    assert sp.factor(limit.det()-x*x-y*y+sp.Rational(1,4)) == 0
    assert sp.factor(sp.trace(limit**2)-sp.Rational(3,2)-2*(x*x+y*y)) == 0
    # Direct evaluation of the full nonlinear Gibbons-Hawking formula.
    Fn = sp.lambdify((rho,z,K),[p,sp.diff(p,rho),sp.diff(p,z)]+entries,'numpy',cse=True)
    for scale in (100,1000,10000):
        err = 0.
        for radius in (0., .2, .49, .51, .8):
            for angle in np.linspace(0,2*np.pi,12,endpoint=False):
                X, Y = radius*np.cos(angle), radius*np.sin(angle)
                value, pr, pz, aa, ab, bb, az = Fn(1+X/scale,Y/scale,scale)
                epsilon = 1/scale**2
                V = 1+epsilon*value
                grad = np.array([pr,pz,0])
                hessian = np.array([[aa,ab,0],[ab,bb,0],[0,0,az]])
                W = (V*hessian + epsilon*(np.dot(grad,grad)*np.eye(3)-3*np.outer(grad,grad)))/V**3
                target = np.array([[.5+X,-Y,0],[-Y,.5-X,0],[0,0,-1]])
                err = max(err, np.linalg.norm(W-target,ord=2))
        assert err < 15/scale
    print("Axisymmetric solid-harmonic jet, all four scaled Hessian limits, determinant and norm verified exactly. The full nonlinear matrices pass independent scale tests.")


if __name__ == '__main__':
    mp.mp.dps = 55
    critical_quadratic()
    width_certificate()
    independent_jets()
    ring_model()
