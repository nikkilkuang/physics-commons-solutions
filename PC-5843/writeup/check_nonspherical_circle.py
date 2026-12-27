"""Nil and hyperbolic STU cone normalization, angular ladders and physical charged rows."""

import mpmath as mp
import sympy as sp


def horizon_normalization():
    X,Y,delta = sp.symbols("X Y delta", positive=True)
    scalars = [X,Y,1/(X*Y)]
    k = sum(scalars)
    S2 = sum(1/s for s in scalars)
    A = delta**2+k**2
    a = 1-4*S2/A
    h = [1/(A*s) for s in scalars]
    H = sum(h)
    c = [2*(hi-H/3) for hi in h]
    for i in range(3):
        g = (1+2*a)/3+2*c[i]
        assert sp.factor(g-(delta**2+(2*scalars[i]-k)**2)/A) == 0
    assert sp.factor(a-(delta**2+k**2-4*S2)/A) == 0
    vertical, radial = sp.symbols("vertical radial")
    cone = delta*vertical**2+(radial-k*vertical)**2/delta
    complete = delta/A*(radial**2+(A*vertical/delta-k*radial/delta)**2)
    assert sp.factor(cone-complete) == 0
    print("Unit-radius horizon completion, nonzero logarithmic drift and all three positive species-square identities hold over the rational function field.")


def ladder_in_coordinates():
    eta = sp.symbols("eta", real=True)
    a,q,p,s = sp.symbols("a q p s", real=True)
    G = 1-a*eta**2
    # In an orthonormal frame rotated through angle alpha, P=X+iY acts
    # on exp(i s alpha + i q psi + i p phi) by the following radial expression.
    # The contact curvature is d eta wedge d phi and the frame connection is G'/2 d phi.
    def raise_down(f,weight):
        momentum = p-q*eta-weight*G.diff(eta)/2
        return sp.sqrt(G)*f.diff(eta)-momentum*f/sp.sqrt(G)
    def adj_up(f,weight):
        momentum = p-q*eta-weight*G.diff(eta)/2
        return -sp.sqrt(G)*f.diff(eta)-momentum*f/sp.sqrt(G)
    def horizontal(f,weight):
        momentum = p-q*eta-weight*G.diff(eta)/2
        return -(G*f.diff(eta)).diff(eta)+momentum**2*f/G
    f = sp.Function("f")(eta)
    L = horizontal(f,s)
    assert sp.simplify(adj_up(raise_down(f,s),s-1)-L+(q-a*s)*f) == 0
    assert sp.simplify(raise_down(adj_up(f,s),s+1)-L-(q-a*s)*f) == 0
    def casimir(f,weight):
        return horizontal(f,weight)+(a*weight**2-2*q*weight)*f
    comm = casimir(raise_down(f,s),s-1)-raise_down(casimir(f,s),s)
    assert sp.factor(comm) == 0
    print("Both magnetic Hessian factorizations and the common Casimir commute exactly in an independent local chart at arbitrary curvature and frame spin.")


def symmetric_matrix(a, species, q, L):
    root = list(map(mp.sqrt,species))
    S = sum(species)
    H = mp.matrix(8)
    H[0,0],H[7,7] = -3*q-1,3*q+2*a
    for i in range(3):
        H[0,i+1] = mp.sqrt(L+q)*root[i]
        H[7,4+i] = mp.sqrt(L-3*q-2*a)*root[i]
        for j in range(3):
            H[i+1,j+1] = (-q+2*species[i]-S if i==j else 0)-root[i]*root[j]
            H[i+4,j+4] = (q if i==j else 0)-root[i]*root[j]
            if i!=j:
                H[i+1,j+4] = mp.sqrt(L-q)*root[3-i-j]
    for i in range(8):
        for j in range(i+1,8):
            # Last edge was filled in the lower triangle, all others in upper.
            if j==7:
                H[i,j] = H[j,i]
            else:
                H[j,i] = H[i,j]
    return H


def check_physical_rows():
    mp.mp.dps = 65
    cases = [(list(map(mp.mpf, [1,1,1])),mp.sqrt(3),1,3),
             ([mp.mpf(2),mp.mpf(1),mp.mpf("0.5")],mp.sqrt(7)/2,3,15),
             ([mp.mpf(2),mp.mpf(1),mp.mpf("0.5")],mp.mpf("0.6"),2,7),
             (list(map(mp.mpf,[1,1,1])),mp.mpf("0.4"),mp.mpf(".05"),mp.mpf(".11"))]
    worst = 0
    for x,delta,q,ell in cases:
        A = delta**2+sum(x)**2
        a = 1-4*sum(1/xi for xi in x)/A
        S = 1+2*a
        g = [a+4/(A*xi) for xi in x]
        c = mp.matrix([(gi-S/3)/2 for gi in g])
        assert min(g)>0 and ell >= q and ell >= 3*q+2*a-mp.mpf("1e-60")
        H = symmetric_matrix(a,g,q,ell)
        vals, _ = mp.eigsy(H)
        n = 3
        z = n+1j*q*sum(x)/delta
        T = z*z
        v = ell+q*q-T
        p = q*q-T
        B = p*p+(1-2*ell)*p-3*(ell*ell-q*q)
        M = (ell+p)**2+S*p/3-q*q
        # Evaluate the minimal curvature row using the two Hessian eigenplane
        # responses, independently of evaluating its quartic in the matrix.
        def V(s):
            return s*s-q*q
        def horizontal(s):
            return s-ell
        def trace(s):
            return V(s)+horizontal(s)
        s = 1+z
        b = a-1
        rv = -V(s-1)*trace(s)/2
        rh = -horizontal(s-1)*trace(s)/2-b*horizontal(s)
        R = 2*(rv+rh)
        W = (trace(s-2)*R-2*b*(V(s)-horizontal(s)))/2-8*b*rv/3
        Q = -2*(trace(s-3)*W+b*(-(s-2)-ell)*R
                +2*b*(rv-rh+b*horizontal(s)-b*V(s)))
        basis = mp.matrix([[1/mp.sqrt(2),1/mp.sqrt(6)],[-1/mp.sqrt(2),1/mp.sqrt(6)],
                           [0,-2/mp.sqrt(6)]])
        original = mp.matrix(3)
        original[0,0] = Q-24*mp.fdot(c,c)*(ell**2-q*q)
        projected = basis.T*c
        species_row = M*mp.eye(2)-4*p*basis.T*mp.diag(c)*basis
        for i in range(2):
            original[0,1+i] = -8*B*projected[i]
            original[1+i,0] = B*projected[i]/3
            for j in range(2):
                original[1+i,1+j] = species_row[i,j]
        det = mp.det(original)
        assert abs(det)>1
        worst = max(worst,abs(mp.fprod(v-x for x in vals)-det)/abs(det))
    assert worst < mp.mpf("1e-58")
    print("Real matrix against three physical complex-weight rows at four Nil/negative-curvature inputs: maximum relative error",
          mp.nstr(worst,5))


if __name__ == "__main__":
    horizon_normalization()
    ladder_in_coordinates()
    check_physical_rows()
