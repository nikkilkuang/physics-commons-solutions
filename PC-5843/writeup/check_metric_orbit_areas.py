"""Horizon metric inversion from areas of maximal-torus orbits."""
from itertools import combinations
import mpmath as mp
import sympy as sp

from check_electric_distribution import fixtures

R = sp.Rational
t = sp.Symbol("t")


def divided_difference(nodes, values):
    return sp.factor(sum(f/sp.prod(x-y for y in nodes if y != x)
                         for x, f in zip(nodes, values)))


def minimal_inverse():
    L, S, K = sp.symbols("L S K", positive=True)
    p = [K*(S-L*x)/(1+L*x) for x in [R(1,4), R(1,2), R(3,4)]]
    r = sp.factor((p[0]-p[1])/(p[1]-p[2]))
    z = sp.factor(p[0]/p[2])
    assert sp.factor(4*(r-1)/(3-r)-L) == 0
    assert sp.factor(L*(3*z-r)/(4*(z-r))-S) == 0
    assert sp.factor(z.diff(S)) == -8*L*(3*L+4)/((L+4)*(3*L-4*S)**2)
    print("Minimal inverse, including strict monotonicity on every fixed r, is exact.")


def full_spacetime_orbit():
    # Restrict the published 5D Calabi metric to its two primitive angular
    # directions at positive r, keep the full rank-one time correction, and
    # only then take the horizon limit. All formulas here use g=1.
    a, b, e, k, m, radial = sp.symbols("a b e k m radial")
    charges = [k, m, -k-m]
    B = (a+b+(a-b)*e)/2
    G = (1-e*e)*B
    D = 1-(a+b)/2-3*(a-b)*e/2
    c1 = -sum(x*x for x in charges)/6
    T = 1-2*D+a*b-a*a-b*b-c1
    K2 = (-9*a*a*b*b+6*a*b*(1+a+b)**2-(1+a+b)**3*(a+b-R(1,3))
          +4*sp.prod(charges)/3-2*c1*(a*a+b*b-a*b+c1/2-1))
    horizon_H = sp.prod(D+x for x in charges)
    radial_H = sp.prod(3*radial+D+x for x in charges)
    # sigma, dphi are an angular basis. Check the primitive Jacobian.
    change = sp.Matrix([[(1-e)/a, (1+e)/b], [-1/a, 1/b]])
    assert change.det().factor() == 2/(a*b)
    base = sp.diag(radial*(1+radial)/4, radial*G/4)
    omega = sp.Matrix([radial/2+(1-B)/2-T/(12*radial),
                       G*(a-b)*(1/B-1/radial)/4])
    # The sign of the second component depends on tau=+-G dphi. The
    # diagonal inverse means its sign drops out of the determinant.
    contraction = (omega.T * base.inv() * omega)[0]
    margin = sp.factor(1-(3*radial)**3*contraction/radial_H)
    at_cut = margin.subs(radial, 0)
    assert sp.factor(4*horizon_H*at_cut-3*K2) == 0
    angular_factor = sp.cancel(base.det()*change.det()**2/(3*radial)**2)
    assert sp.factor(angular_factor.subs(radial,0)-G/(36*a*a*b*b)) == 0
    # det gamma_ang = angular_factor(0) H^(2/3) margin(0).
    # gamma_etaeta = H^(1/3)/(12G). Thus the full cut density is constant.
    rel = angular_factor.subs(radial,0)*at_cut*horizon_H/(12*G)
    assert sp.factor(rel-K2/(24*a*b)**2) == 0
    u, v, L, S = sp.symbols("u v L S", positive=True)
    us = [u, v, 1/(u*v)]
    U = sum(us)
    M = U+L+S
    root_params = {a:S/M,b:(S-L)/M,e:1-2*t,
                   k:(3*us[0]-U)/M, m:(3*us[1]-U)/M}
    assert sp.factor(B.subs(root_params)-(S-L*t)/M) == 0
    for ci, ui in zip(charges,us):
        assert sp.factor((D+ci).subs(root_params)-3*(L*t+ui)/M) == 0
    print("The primitive orbit determinant follows independently by restricting the full five-dimensional metric.")


def five_samples():
    qtest = sp.Symbol("v")
    nodes = [R(i,6) for i in range(1,6)]
    for us_in, _, L, cases in fixtures():
        us = list(map(sp.sympify,us_in))
        for S, *_ in cases:
            q = L/S
            H = sp.prod(L*t+u for u in us)
            Y = [H.subs(t,x)/(1-q*x)**3 for x in nodes]
            Phi = divided_difference(nodes,[(1-qtest*x)**3*y for x,y in zip(nodes,Y)])
            assert sp.factor(Phi.subs(qtest,q)) == 0
            quotient = sp.Poly(sp.cancel(Phi/(qtest-q)),qtest)
            assert quotient.count_roots(0,q) == 0
            slope = 3*sp.prod(L+q*u for u in us)/sp.prod(1-q*x for x in nodes)
            assert sp.factor(Phi.diff(qtest).subs(qtest,q)+slope) == 0
            recovered = sp.interpolate([(x,(1-q*x)**3*y) for x,y in zip(nodes[:4],Y[:4])],t)
            cubic = sp.Poly(recovered/recovered.subs(t,0),t)
            assert cubic.LC() == L**3
            assert sp.expand(cubic.as_expr()-H) == 0
            print("Five orbit areas recover L, q, u =",L,q,us,"; physical pole is simple.")


def four_sample_ambiguity():
    # Perturb q at four fixed nodes. Certify an actual second, three-distinct
    # KLR geometry by rational sign brackets for every root of its cubic.
    us = [R(1,2),sp.S.One,sp.Integer(2)]
    L = R(1,4)
    q = R(1,8)
    nodes = [R(i,5) for i in range(1,5)]
    H = sp.prod(L*t+u for u in us)
    Y = [H.subs(t,x)/(1-q*x)**3 for x in nodes]
    v = q+R(1,100000)
    trial = sp.Poly(sp.interpolate([(x,(1-v*x)**3*y) for x,y in zip(nodes,Y)],t),t)
    trial = sp.Poly(trial.as_expr()/trial.TC(),t)
    for lo,hi in [(-9,-7),(-5,-3),(-3,-1)]:
        assert trial.eval(lo)*trial.eval(hi)<0
    # L'^3 is rational. The regularity coefficient M-w^2/4 can be
    # tested exactly after multiplication by L'^2. With coefficients
    # B1,B2,B3 the value 4L'^2 c'=4(B2+B3+B3/v)-(B1-B3/v)^2.
    B3,B2,B1,_ = trial.all_coeffs()
    assert 4*(B2+B3+B3/v)-(B1-B3/v)**2>0
    for i,j in combinations(range(4),2):
        assert trial.eval(nodes[i])*(1-v*nodes[j])**3*Y[j] == trial.eval(nodes[j])*(1-v*nodes[i])**3*Y[i]
    x = R(1,2)
    assert (trial.eval(x)*(1-v*nodes[0])**3*Y[0]
            != trial.eval(nodes[0])*(1-v*x)**3*H.subs(t,x)/(1-q*x)**3)
    print("Four relative orbit areas agree for regular KLR data at q =",q,"and",v,"; the midpoint separates them.")


def independent_measurement():
    # Numerical construction of the torus area using both 2pi-periodic vector
    # lengths and their inner product in the published near-horizon metric.
    mp.mp.dps = 78
    conv = lambda x: mp.mpf(str(sp.N(x,86)))
    max_error = mp.mpf(0)
    for u_in, unused, L_in, cases in fixtures():
        us = list(map(conv,u_in)); L = conv(L_in)
        for S_in, a_in, b_in, k_in in cases:
            S,a,b = map(conv,(S_in,a_in,b_in)); k=list(map(conv,k_in))
            c1 = sum(x*y for x,y in combinations(k,2))/3
            K2 = (-9*a*a*b*b+6*a*b*(a+b+1)**2-(a+b+1)**3*(a+b-mp.mpf(1)/3)
                  +4*mp.fprod(k)/3-2*c1*(a*a+b*b-a*b+c1/2-1))
            def orbit(e):
                B=(a+b+(a-b)*e)/2
                D=1-(a+b)/2-3*(a-b)*e/2
                G=(1-e*e)*B
                T=1-2*D+a*b-a*a-b*b-c1
                cube=mp.root(mp.fprod(D+x for x in k),3)
                sig=[(1-e)/a,(1+e)/b]
                tau=[G/a,-G/b]
                def gram(i,j):
                    return ((T*T+K2)*tau[i]*tau[j]/(16*G)+(4*cube**3-3*T*T)*sig[i]*sig[j]/48
                            +3*T*(a-b)*(sig[i]*tau[j]+sig[j]*tau[i])/16)/cube**2
                angular_area=(2*mp.pi)**2*mp.sqrt(gram(0,0)*gram(1,1)-gram(0,1)**2)
                return angular_area,angular_area*mp.sqrt(cube/(12*G))
            # Gauss-Legendre quadrature stays in the open orbit interval.
            volume=mp.quadgl(lambda e:orbit(e)[1],[-1,1])
            for xx in [mp.mpf(i)/6 for i in range(1,6)]+[mp.mpf('1e-16'),1-mp.mpf('1e-16')]:
                e=1-2*xx
                area=orbit(e)[0]
                observed_frac=mp.quadgl(lambda y:orbit(y)[1],[e,1])/volume
                measured=area**2/(4*volume**2*xx*(1-xx))
                expected=(S-L*xx)/mp.root(mp.fprod(L*xx+u for u in us),3)
                max_error=max(max_error,abs(observed_frac-xx),abs(measured/expected-1))
    assert max_error < mp.mpf("1e-55")
    print("Published primitive Gram matrices and integrated percentiles, maximum discrepancy",mp.nstr(max_error,7))


if __name__ == "__main__":
    minimal_inverse()
    full_spacetime_orbit()
    five_samples()
    four_sample_ambiguity()
    independent_measurement()
