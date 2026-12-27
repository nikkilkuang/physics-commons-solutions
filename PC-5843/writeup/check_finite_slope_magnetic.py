"""Check the pure magnetic joint seed at nonzero signed radial slope, through order five."""

import mpmath as mp
import numpy as np
import sympy as sp

from check_nonlinear_stu_seed import physical_rows


def nonzonal_angular_factors():
    # Real highest-weight pair cos(8 phi) has isolated maxima, not a zonal orbit.
    eta, weights = np.polynomial.legendre.leggauss(40)
    z, phi = np.meshgrid(eta, 2*np.pi*np.arange(96)/96, indexing="ij")
    weight = weights[:, None]/192
    def harmonic(j):
        if j == 0:
            return np.ones_like(z), np.zeros_like(z), np.zeros_like(z)
        radius = (1-z*z)**(j/2)
        return (radius*np.cos(j*phi), -j*z*radius*np.cos(j*phi)/(1-z*z),
                -j*radius*np.sin(j*phi))
    y, dy, py = harmonic(8)
    angular_error = 0
    for ell in (0, 16):
        h, dh, ph = harmonic(ell)
        overlap = np.sum(weight*h*y*y)
        assert overlap > 0
        square = np.sum(weight*h*((1-z*z)*dy*dy+py*py/(1-z*z)))/overlap
        mixed = np.sum(weight*y*((1-z*z)*dy*dh+py*ph/(1-z*z)))/overlap
        angular_error = max(angular_error, abs(square-(72-ell*(ell+1)/2)),
                            abs(mixed-ell*(ell+1)/2))
    assert angular_error < 1e-12
    print("Real tesseral input: direct angular stress projections agree with integration by parts to",
          format(angular_error, ".4g"))


def radial_check():
    mp.mp.dps = 60
    a = (2+mp.sqrt(13))/108
    n, j = 2, 8
    L = a*j*(j+1)
    d = ((1+2*a)/3-(L-4)**2/4)/4
    theta = mp.acos(1-mp.sqrt(2)/100)/3
    c = mp.matrix([2*d*mp.cos(theta+2*mp.pi*i/3) for i in range(3)])
    p = mp.matrix([ci+(ci*ci-mp.fdot(c,c)/3)/d for ci in c])
    _, basis = physical_rows(a, c, n, j)
    assert mp.norm(physical_rows(a,c,n,j)[0]*mp.matrix([0, *list(basis.T*p)])) < mp.mpf("1e-54")
    w = lambda t: mp.hyp2f1(n,n+1,2*n+1,-t)
    def first(t):
        return n*w(t)+t*mp.diff(w,t)
    def adj(fun,t):
        return (1-2*n)*fun(t)-t*mp.diff(fun,t)
    for t in (mp.mpf("-0.4"), mp.mpf("0.23"), mp.mpf("1.7")):
        flux = lambda s: (1+s)*first(s)
        assert abs(n*flux(t)+t*mp.diff(flux,t)-n*n*w(t)) < mp.mpf("1e-55")

    # Adjoint of the radial derivative on a test potential x * test(t) * Z,
    # integrated with dt=d(log x). These entries include the derivatives of S=1+Dx.
    for ell in (0,16):
        ell_L = a*ell*(ell+1)
        def stress(t):
            s, v = 1+t, first(t)
            vertical, horizontal = n*n*w(t), s*v-L*w(t)
            determinant = vertical*horizontal-s*v*v*(L-ell_L/2)
            diag = (vertical**2-horizontal**2)/4
            return (diag-determinant/6, -diag-determinant/6,
                    s*(vertical+horizontal)*v*ell_L/2, determinant)
        def source(t):
            first_row = lambda s: stress(s)[0]
            term = lambda s: (1+s)*adj(first_row,s)
            horizontal = lambda s: (1+s)*stress(s)[1]+stress(s)[2]
            gravity = adj(term,t)+adj(horizontal,t)-ell_L*stress(t)[1]
            squared = mp.matrix([v*v for v in p])
            return mp.matrix([48*mp.fdot(p,p)*gravity,
                              *list(4*stress(t)[3]*basis.T*squared)])
        source0 = source(0)
        source1 = mp.matrix([mp.diff(lambda s: source(s)[k],0) for k in range(3)])
        k4, _ = physical_rows(a,c,4,ell)
        k5, _ = physical_rows(a,c,5,ell)
        v4 = mp.lu_solve(k4,-source0)
        # A_D x^4 = 16 x^4 + 20 D x^5. The divided difference applies to each
        # polynomial entry of K(A_D), including the two off-diagonal matter rows.
        for slope in (mp.mpf(-2), mp.mpf(3)):
            v5 = mp.lu_solve(k5,-slope*(source1+20*(k5-k4)*v4/9))
            r4 = (30-ell_L)*v4[0]
            r5 = (42-ell_L)*v5[0]+35*slope*v4[0]
            ric3 = -8*r4
            ric4 = -(25*r5+20*slope*r4)/2+75*slope*v4[0]/2
            h = [(1-a+6*ci)/12 for ci in c]
            back = slope*sum(1/hi for hi in h)/12
            fixed_lapse4 = ric4+3*back*ric3
            assert 0 < min(h)
            lo, hi = (mp.mpf("2.4"),mp.mpf("2.41")) if ell == 0 else (mp.mpf("31.7"),mp.mpf("31.8"))
            assert lo < ric3 < hi
            # Directly differentiate the unexpanded Ricci endomorphism at nonzero
            # radius, then use the exact reference lapse. The metric's first
            # variation is zero, so the quadratic reparametrization uses this lapse.
            def euler(fun,x):
                return x*mp.diff(fun,x)
            def vertical(fun,x,weight):
                weighted = lambda s: (1+slope*s)*(euler(fun,s)+weight*fun(s))
                return euler(weighted,x)+weight*weighted(x)
            metric = lambda x: v4[0]*x**4+v5[0]*x**5
            def trace(x):
                return vertical(metric,x,1)+(1+slope*x)*(euler(metric,x)+metric(x))-ell_L*metric(x)
            def curvature(x):
                return -vertical(trace,x,0)/(2*x)+3*slope*vertical(metric,x,1)/2
            radius = mp.mpf("1e-10")
            normalized_lapse = radius*(mp.fprod(h)/mp.fprod(hi+slope*radius/4 for hi in h))**(mp.mpf(1)/3)
            observed = (curvature(radius)/normalized_lapse**3-ric3)/normalized_lapse
            assert abs(observed-fixed_lapse4) < mp.mpf("1e-5")*(1+abs(fixed_lapse4))
            small = slope*mp.mpf("1e-13")
            assert mp.norm(source(small)-source0-small*source1) < 10**5*small**2
            print("Degree",ell,"slope",int(slope),"fixed-lapse powers 3,4:",
                  mp.nstr(ric3,16),mp.nstr(fixed_lapse4,16))


def symbolic_weights():
    n,k = sp.symbols("n k", positive=True, integer=True)
    ratio = -(n+k-1)*(n+k)/(k*(2*n+k))
    assert sp.cancel(((n+k)**2-n**2)*ratio+(n+k-1)*(n+k)) == 0
    # Even an angle-dependent lapse perturbation at first order in amplitude
    # cannot shift a constant background or a vanishing linear Ricci response.
    x,y,b,s,z,t,r,h,amp = sp.symbols("x y b s z t r h amp")
    inverse = y+b*y**2+amp*z*y**3+t*y**3
    result = sp.series(amp**2*(r*inverse**3+h*inverse**4),y,0,5).removeO().expand()
    assert sp.expand(result-amp**2*(r*y**3+(h+3*b*r)*y**4)) == 0
    print("Exact all-order hypergeometric recurrence and fixed-lapse reversion through fourth power verified.")


if __name__ == "__main__":
    symbolic_weights()
    nonzonal_angular_factors()
    radial_check()
