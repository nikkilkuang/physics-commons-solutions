"""Two scalar tests for a nonspherical perturbation of a homogeneous electric cone."""
from itertools import product

import mpmath as mp
import sympy as sp

from check_hopf_stu import gravitational_quartic


def cone_residuals():
    n, eigen, curvature = sp.symbols("n L A")
    radial_curvature = 2*(curvature - 1)

    def d(k):
        return k*(k+1) - eigen

    # Relative variations of the horizontal area a and H=a|dx|^2 in moment
    # coordinates, from varying the integrable connection by p'(x) d^c Y.
    area, volume_speed = -eigen, d(n)
    trace = (n+2)*volume_speed-2*area
    scalar = -d(n+1)*volume_speed-radial_curvature*area
    w = (d(n-1)*scalar-radial_curvature*n*volume_speed)/2 + 2*radial_curvature*n*trace/3
    master = (d(n-2)*w + radial_curvature*(d(n)-2*n)*trace/2
              - radial_curvature*eigen*scalar/2)
    quartic = gravitational_quartic(eigen-n*n, eigen, 0, 1+2*curvature)
    assert sp.factor(quartic+2*master) == 0
    aligned = -scalar
    normal = (2*n+1)*aligned+radial_curvature*(volume_speed-area)
    resultant = sp.factor(sp.resultant(quartic, normal, eigen))
    h0 = 3328*n**6+5888*n**5+3488*n**4+944*n**3+161*n**2+14*n+1
    h1 = -256*n**6+256*n**5+1312*n**4+1456*n**3+583*n**2+94*n+11
    h2 = 24*(2*n+1)**2
    assert sp.factor(resultant - 16*n**4*(1-curvature)**3*(n+1)**2 *
                     (h0+curvature*h1+curvature**2*h2)/9) == 0
    # Verify the direct sign certificate at any first angular order, u=1.
    k = sp.symbols("k", positive=True)
    l_star = n*(n+1)+k
    v_star = k/l_star
    p_star = (n+2)*v_star-2
    assert sp.factor(p_star-n*(k-2*(n+1))/l_star) == 0
    assert sp.expand(d(n-2).subs(eigen,l_star) - (2-4*n-k)) == 0
    lower = h0-sum(abs(c)*n**i[0] for i,c in sp.Poly(h1,n).terms())
    assert sp.expand(lower - (3072*n**6+5632*n**5+2176*n**4
                              -512*n**3-422*n**2-80*n-10)) == 0
    # Algebraic stress cases. The first passes the scalar constraint before
    # imposing the field equations. The second is an actual gravitational
    # resonance before either new scalar condition is imposed.
    cases = [(1,2,sp.Rational(1,2)), (1,2,sp.Rational(1,6)),
             (3,5,sp.Rational(1,2)), (3,5,sp.Rational(4,7))]
    calculated = []
    for order, degree, a in cases:
        sub = {n:order,eigen:a*degree*(degree+1),curvature:a}
        calculated.append(tuple(sp.factor(f.subs(sub)) for f in (scalar, normal, master)))
    assert calculated[0] == (0,-2,12)
    assert calculated[1][2] == 0 and all(calculated[1][:2])
    assert all(q[0] == 0 and q[2] != 0 for q in calculated[2:])
    print("The independent moment calculation is exactly -Q/2. "
          "Both sign certificates and the resultant in L agree coefficientwise.")
    print("Cone controls (scalar coefficient, transnormal residual, master coefficient):", calculated)
    return calculated


def metric_control():
    """Compute Ricci by real Christoffel symbols for the n=1, j=2 control."""
    x, y = sp.symbols("x y", positive=True)
    coordinates = (x, y, sp.Symbol("psi"), sp.Symbol("phi"))
    G = 1-y*y/2
    harmonic = (3*y*y/2-1)/2
    a, U = x, x
    da, dU = -3*x**2*harmonic, 2*x**2*harmonic
    sig = sp.Matrix([0,0,1,y])
    dsig = sp.Matrix([0,0,0,2*x*G*harmonic.diff(y)])
    horizontal = sp.diag(0,1/G,0,G)
    g = sp.diag(1/U,0,0,0) + U*sig*sig.T + a*horizontal
    dg = (sp.diag(-dU/U**2,0,0,0) + dU*sig*sig.T +
          U*(dsig*sig.T+sig*dsig.T) + da*horizontal)
    simp = sp.factor
    gi = g.inv().applyfunc(simp)
    dgi = (-gi*dg*gi).applyfunc(simp)
    axes = range(4)
    def lower(metric, i, j, k):
        return (metric[k,j].diff(coordinates[i])+metric[k,i].diff(coordinates[j])
                -metric[i,j].diff(coordinates[k]))/2
    gamma, dgamma = {}, {}
    for k,i,j in product(axes,repeat=3):
        gamma[k,i,j] = simp(sum(gi[k,l]*lower(g,i,j,l) for l in axes))
        dgamma[k,i,j] = simp(sum(dgi[k,l]*lower(g,i,j,l)
                                 +gi[k,l]*lower(dg,i,j,l) for l in axes))
    ric, dric = sp.zeros(4), sp.zeros(4)
    for i,j in product(axes,repeat=2):
        ric[i,j] = simp(sum(gamma[k,i,j].diff(coordinates[k])
                            -gamma[k,i,k].diff(coordinates[j]) for k in axes) +
                        sum(gamma[k,l,k]*gamma[l,i,j]-gamma[k,l,j]*gamma[l,i,k]
                            for k,l in product(axes,repeat=2)))
        dric[i,j] = simp(sum(dgamma[k,i,j].diff(coordinates[k])
                             -dgamma[k,i,k].diff(coordinates[j]) for k in axes) +
                         sum(dgamma[k,l,k]*gamma[l,i,j]+gamma[k,l,k]*dgamma[l,i,j]
                             -dgamma[k,l,j]*gamma[l,i,k]-gamma[k,l,j]*dgamma[l,i,k]
                             for k,l in product(axes,repeat=2)))
    endomorphism = (gi*ric).applyfunc(simp)
    delta_endomorphism = (gi*dric+dgi*ric).applyfunc(simp)
    scalar, delta_scalar = simp(endomorphism.trace()), simp(delta_endomorphism.trace())
    assert scalar == -1/x and delta_scalar == 0
    def grad(u):
        return sp.Matrix([u.diff(i) for i in coordinates])
    def div_density(vector):
        return simp(sum(vector[i].diff(coordinates[i]) for i in axes))
    def div_variation(flux, dflux):
        return simp(div_density(da*flux+a*dflux)/a-da*div_density(a*flux)/a**2)
    flux = gi*grad(scalar)
    dflux = dgi*grad(scalar)+gi*grad(delta_scalar)
    lap = div_density(a*flux)/a
    dlap = div_variation(flux,dflux)
    W = simp(lap/2+2*(endomorphism**2).trace()/3-scalar**2/3)
    dW = simp(dlap/2+4*(endomorphism*delta_endomorphism).trace()/3-2*scalar*delta_scalar/3)
    total = gi*grad(W) + endomorphism*flux
    dtotal = dgi*grad(W)+gi*grad(dW)+delta_endomorphism*flux+endomorphism*dflux
    master = div_variation(total,dtotal)
    assert simp(master - 12*harmonic/x**2) == 0
    print("Direct real Christoffel and Ricci variation on the integrable "
          "four-metric gives scalar variation 0 and master residual 12*Y/x^2.")


def physical_reference():
    mp.mp.dps = 72
    largest = mp.mpf(0)
    count = 0
    for ell,rh in [(mp.mpf("1.2"),mp.mpf("0.4")), (mp.mpf("0.8"),mp.mpf("1.3")),
                   (mp.mpf("2"),mp.mpf("3.1"))]:
        a = 1/(1+3*(rh/ell)**2)
        alpha = ell**2*(1-a)/12
        for m in map(mp.mpf, ("1.001","1.34","2.7","7.9")):
            R = m*rh
            lapse = lambda b: 1-(rh/b)**2
            grr = lapse(R)**2*(1+(R/ell)**2+2*(rh/ell)**2)
            potential = lambda b: lapse(b)/(1-lapse(b))
            x = a*(R**2-rh**2)/4
            direct_grad = grr*mp.diff(lapse,R)**2
            f = lapse(R)
            predicted_grad = f**2*(1-f)**2*(1+(4*alpha/ell**2-1)*f)/alpha
            for measured,wanted in [(x,alpha*potential(R)),(a*R/2,alpha*mp.diff(potential,R)),
                                    (direct_grad,predicted_grad)]:
                largest=max(largest,abs(measured-wanted)/(1+abs(wanted)))
            count+=1
    assert largest < mp.mpf("1e-65")
    print("The areal-radius spacetime metric at",count,"radii agrees with both "
          "the fractional lapse moment and the transnormal law; largest scaled discrepancy",
          mp.nstr(largest,12))


if __name__ == "__main__":
    cone_residuals()
    metric_control()
    physical_reference()
