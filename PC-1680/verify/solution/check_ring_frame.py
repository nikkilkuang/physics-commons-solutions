"""Full metric and thin-limit checks for the black-ring bifurcation restriction."""
import mpmath as mp

from check_ring_probe_curvature import ps_metric

mp.mp.dps = 65


def direct_determinant(u, t, x, j):
    # The paper's mostly-minus signature changes both diagonal signs but preserves
    # the two-dimensional determinant. Use the actual three-by-three time/angle block.
    nu, lam = u*u*t, u*(1+t)
    y = -(u+(1-u)*j)/u
    h = 1+lam**2-nu**2+2*lam*nu*(1-x*x)*y+2*x*lam*(1-y*y*nu**2)+x*x*y*y*nu*(1-lam**2-nu**2)
    block, _ = ps_metric(x,y,nu,lam,mp.mpf(1))
    # Rationalized angular velocity ratio evaluated from the physical square-root formula.
    ratio = 2*mp.sqrt(nu)*(lam*lam+(1-nu)**2)/(lam*(lam*(1+nu)+(1-nu)*mp.sqrt(lam*lam-4*nu)))
    basis = mp.matrix([[1,0], [0,1], [0,ratio]])
    tau = -mp.det(basis.T*block*basis)
    # Undo the positive common prefactor to compare with the limiting polynomial.
    f = tau*(x-y)**2*h*(u*(1+t))**2/(2*(1+u*y))
    return tau, f


def threshold():
    f = lambda t: 4*t**3+4*t*t-3*t-4
    low, high = mp.mpf(15)/16, mp.mpf(9375649)/10**7
    for _ in range(160):
        mid = (low+high)/2
        if f(mid)<0:
            low = mid
        else:
            high = mid
    tc = (low+high)/2
    print("Cubic threshold", mp.nstr(tc,19), "bracket width", mp.nstr(high-low,4))
    for t in (mp.mpf(15)/16,tc,mp.mpf(19)/20):
        j = t*(2*t+1)/(2*(1+t))
        target = -t*f(t)/(4*(1+t))
        errors = []
        for u in (mp.mpf('1e-2'),mp.mpf('1e-4'),mp.mpf('1e-6')):
            _, measured = direct_determinant(u,t,mp.mpf(0),j)
            errors.append(abs(measured-target))
        assert errors[-1]<mp.mpf('3e-12') and errors[-1]<errors[-2]/9000
        print("Thin midlatitude",mp.nstr(t,12),"limiting coefficient",mp.nstr(target,10),
              "full-metric error at u=1e-6",mp.nstr(errors[-1],5))
    return tc


def fixed_ratio_thin_limit():
    radii = [mp.mpf(n)/10 for n in (1, 3, 6, 9)]
    anchor = mp.mpf(2)/5
    for ratio in (mp.mpf(3)/2, mp.mpf(2), mp.mpf(7)/2):
        errors = []
        for u in map(mp.mpf, ("0.001", "0.00001", "0.0000001")):
            beta = ratio*u/(1+u*u)
            v = 2*beta/(1+mp.sqrt(1-4*beta*beta))
            nu, lam = u*u*v*v, u*(1+v*v)
            k = mp.matrix([0, ratio, -1])

            def scaled_square(x, radius):
                block, normal = ps_metric(x, -radius/u, nu, lam, 1)
                meridional_scale = -normal[0]*(1-x*x)*(1+lam*x+nu*x*x)
                return -meridional_scale*(k.T*mp.lu_solve(block, k))[0]

            def limit(radius):
                return ratio**2*(1-radius)**2*(1+radius)/radius**2

            # Subtract two original-metric values to cancel the angular part.
            base = scaled_square(0, anchor)
            current = []
            for radius in radii:
                measured = (scaled_square(0, radius)-base)/(u*u)
                expected = limit(radius)-limit(anchor)
                current.append(abs(measured-expected)/(1+abs(expected)))
            errors.append(max(current))
            for x in (0, -1+u*u, 1-u*u):
                for radius in (u*(1+u), anchor, 1-u*u):
                    assert scaled_square(x, radius) > 0
        assert errors[2] < errors[1]/1000 < errors[0]/1000000
        assert errors[2] < mp.mpf("1e-9")
        print("Fixed-ratio thin radial difference in the full metric", mp.nstr(ratio, 5),
              "maximum scaled errors", *(mp.nstr(err, 5) for err in errors))


if __name__ == "__main__":
    fixed_ratio_thin_limit()
    tc = threshold()
    cnt = 0
    for U in ('0.03','0.25','0.72','0.98'):
        u = mp.mpf(U)
        for t in (mp.mpf('.002'),mp.mpf('.50'),tc,u*u):
            for X in ('-.95','-.1','.7','.97'):
                for Z in ('.01','.4','.70','.97'):
                    tau, _ = direct_determinant(u,t,mp.mpf(X),mp.mpf(Z))
                    assert tau>0
                    cnt += 1
    tau, _ = direct_determinant(mp.mpf(1)/5,(mp.mpf(99)/100)**2,mp.mpf(0),mp.mpf(3)/4)
    expected = -mp.mpf(9555682204756950)/1579177695088957049
    assert abs(tau-expected)<mp.mpf('1e-60')
    print("Full metric tests with timelike span:", cnt, "; exact opposite-sign example tau =", mp.nstr(tau,14))
