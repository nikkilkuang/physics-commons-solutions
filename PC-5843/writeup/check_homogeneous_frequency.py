"""Frequency bounds on a homogeneous STU cone in Gaussian-null coordinates."""
import mpmath as mp
import sympy as sp


def coefficients():
    delta, T, DH, g = sp.symbols('delta T DH g', positive=True)
    horizontal = 1/DH
    vertical = delta**2/DH**2
    h = -g*T*delta/DH
    D0 = delta**2+h**2/vertical
    a = DH/D0
    b = h/(vertical*D0)
    assert sp.simplify(D0-(delta**2+g**2*T**2)) == 0
    assert sp.simplify(1/(D0*horizontal)-a) == 0
    assert sp.simplify(1/(D0*vertical)-(a*a+b*b)) == 0
    n,m,j = sp.symbols('n m j')
    raw = n*(n+1)-sp.I*b*m*(2*n+1)-a*(j*(j+1)-m**2)-(a**2+b**2)*m**2
    z = n-sp.I*b*m
    assert sp.simplify(raw-(z*(z+1)-a*j*(j+1)-(a*a-a)*m*m)) == 0
    print("The three stationary principal coefficients and the completed "
          "angular-frequency square agree exactly.")


def physical_wave():
    mp.mp.dps = 45
    delta = mp.mpf(7)/3
    scalars = [mp.mpf(1), mp.mpf(2), mp.mpf(1)/2]
    T = sum(scalars)
    DH = delta**2+T*T-4*sum(scalars[i]*scalars[k] for i,k in ((0,1),(1,2),(2,0)))
    A, V = 1/DH, delta**2/DH**2
    h = -T*delta/DH
    D0 = delta**2+h*h/V
    a, b = DH/D0, h/(V*D0)

    def metric(r,theta):
        # Ordered as advanced time, radius, polar angle, azimuth, fiber.
        forms = mp.eye(5)
        dv, dr, dtheta, dphi, fiber = [forms[:,i] for i in range(5)]
        sigma = fiber+mp.cos(theta)*dphi
        nu = dr+r*h*sigma
        return (-r*r*delta**2*dv*dv.T+dv*nu.T+nu*dv.T
                +A*(dtheta*dtheta.T+mp.sin(theta)**2*dphi*dphi.T)+V*sigma*sigma.T)

    errors = []
    for n,j in [(1, mp.mpf(1)/2), (4, mp.mpf(3)/2), (7, mp.mpf(2))]:
        m = j
        expected = (n*(n+1)-1j*b*m*(2*n+1)
                    -a*(j*(j+1)-m*m)-(a*a+b*b)*m*m)
        def amp(r,u):
            return r**n*mp.cos(u/2)**(2*j)
        def current(r,u):
            mat = metric(r,u)
            grad = mp.matrix([0,n*amp(r,u)/r,-j*mp.tan(u/2)*amp(r,u),
                              1j*j*amp(r,u),1j*m*amp(r,u)])
            return mp.sqrt(abs(mp.det(mat)))*mp.lu_solve(mat,grad)
        for r,u in [(mp.mpf(1)/3,mp.mpf(2)/5), (mp.mpf(5)/4,mp.mpf(6)/5)]:
            curr = current(r,u)
            div = (mp.diff(lambda R: current(R,u)[1],r)+mp.diff(lambda y: current(r,y)[2],u)
                   +1j*j*curr[3]+1j*m*curr[4])
            measured = div/(mp.sqrt(abs(mp.det(metric(r,u))))*D0*amp(r,u))
            errors.append(abs(measured-expected))
    assert max(errors) < mp.mpf('1e-40')
    print(f"Direct five-metric divergence at six sites/modes: maximum error {float(max(errors)):.3g}.")


def conjugated_block():
    # Use a true scalar principal coefficient and its distinct conjugate.
    # Constant lower-order frame couplings are illustrative and deliberately
    # nonselfadjoint. The proof only needs their linear growth.
    mp.mp.dps = 45
    a = (3-mp.sqrt(5))/2
    ap = (3+mp.sqrt(5))/2
    b = mp.mpf(-2)/7
    drift = [0, 1, -1]
    def block(n,j,spin):
        mat = mp.diag([n*(n+1)-1j*b*m*(2*n+1)-spin*(j*(j+1)-m*m)
                       -(spin**2+b*b)*m*m for m in drift])
        mat[0,1],mat[1,2],mat[2,0]=j+1,mp.mpf(n)/3,-mp.mpf(j)/2
        return mat/n**2
    sizes = [100, 10000, 1000000]
    original, conjugate = [], []
    for n in sizes:
        j = int(mp.nint(n/mp.sqrt(a)))
        original.append(mp.mnorm(block(n,j,a),mp.inf))
        conjugate.append(mp.mnorm(block(n,j,ap)-(1-ap/a)*mp.eye(3),mp.inf))
        assert max(original[-1],conjugate[-1]) < 12/n
    assert original[-1] < original[0]/1000
    print("Conjugate principal limit: target %.9f, final original norm %.4g, conjugate error %.4g."
          % (float(1-ap/a),float(original[-1]),float(conjugate[-1])))


if __name__ == '__main__':
    coefficients()
    physical_wave()
    conjugated_block()
