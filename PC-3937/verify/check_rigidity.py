"""Check static normalization, the Hessian identity, and slow coordinate decay."""
import mpmath as mp
import sympy as sp

a, r, k, w, m = sp.symbols("a r k w m", real=True, nonzero=True)
area = w*a**2
horizon_mass = (a**3+k*a)/2
kappa = (3*a**2+k)/(2*a)
c = 2/(3*(3+k/a**2))
assert sp.simplify(4*w*sp.diff(horizon_mass,a)/sp.diff(area,a)-2*kappa) == 0
assert sp.simplify((sp.Rational(1,3)-c)*kappa*area-w*horizon_mass/3) == 0
assert sp.simplify(c*(3+k/a**2)-sp.Rational(2,3)) == 0

# Boundary completion of the square for the trace-free Hessian identity.
h, un = sp.symbols("h un", nonzero=True)
outer_flux = un*(-sp.Rational(2,3)-h*un)
left = sp.Rational(3,2)*(outer_flux+h*(un+2/(3*h))**2)
assert sp.simplify(left-(sp.Rational(2,3)/h+un)) == 0

# Symbolically differentiate the Kottler lapse in proper distance.
V = sp.sqrt(r**2+k-2*m/r)
ds = lambda u: V*sp.diff(u,r)
assert sp.simplify(ds(V)-(r+m/r**2)) == 0
assert sp.simplify(ds(ds(V))-V*(1-2*m/r**3)) == 0
assert sp.simplify(ds(ds(V))+2*V/r*ds(V)-3*V) == 0
assert sp.simplify(r**2*(2*V/(2*V/r)-ds(V))+m) == 0

# The ambient variation check is independent of the end approximation in check_end.py.
t, S0, S1, U = sp.symbols("t S0 S1 U")
lap8 = -(S1-S0)*(1+U)-24*U  # the value of -8 Delta u in the conformal correction
lhs = lap8 + S1*(1+U) + 6*(1+U)**5
rhs = (S0+6)*(1+U)+6*((1+U)**5-1-5*U)
assert sp.expand(lhs-rhs) == 0
print("Symbolic first-law, static Hessian, boundary-square, flux, and variation checks passed.")

mp.mp.dps = 60
for curv, rad in [(1, "0.7"), (0, "0.8"), (-1, "0.65"), (-1, "1.0"), (-1, "1.3")]:
    a0 = mp.mpf(rad)
    M = (a0**3+curv*a0)/2
    kap = (3*a0**2+curv)/(2*a0)
    Vfun = lambda x: mp.sqrt(x**2+curv-2*M/x)
    # Independent integral solution of the radial Dirichlet problem in proper distance.
    outer = a0 + 2
    u = lambda x: Vfun(x)*mp.quad(lambda y: y/(3*Vfun(y)**3), [x,outer])
    x = a0 + mp.mpf("0.9")
    nr = mp.diff(u,x)*Vfun(x)
    nrr = Vfun(x)*mp.diff(lambda y: Vfun(y)*mp.diff(u,y), x)
    tangent_hess = nr*Vfun(x)/x
    poisson = nrr+2*tangent_hess-3*u(x)+1
    tensor = tangent_hess-u(x)*(1+M/x**3)+mp.mpf(1)/3
    boundary_derivative = mp.diff(u,outer)*Vfun(outer)
    outer_boundary_square = boundary_derivative+outer/(3*Vfun(outer))
    # Integral of V in the metric, cancelling the lapse in dvol.
    volume = mp.quad(lambda y: y**2,[a0,outer])
    c0 = 2/(3*(3+curv/a0**2))
    deficit = mp.mpf(2)/3 * outer**3/2 - volume - c0*kap*a0**2
    err = max(map(abs,(poisson,tensor,outer_boundary_square,deficit)))
    assert err < mp.mpf("1e-48")
    print(f"k={curv:2d}, a={rad}, m={float(M): .9f}, max radial identity residual={mp.nstr(err,4)}")

# An exact Kottler metric in an intentionally slow ALH chart.
# Compute the actual linear CH flux of its two metric eigenvalues.
alpha, amplitude, M, curvature = mp.mpf(7)/4, mp.mpf("0.2"), mp.mpf("0.4"), -1
areal = lambda rho: rho*(1+amplitude*rho**(-alpha))
def chart_flux(rho):
    y = areal(rho)
    Vb2 = rho**2+curvature
    radial_e = Vb2*mp.diff(areal,rho)**2/(y**2+curvature-2*M/y)-1
    angular_e = lambda x: (areal(x)/x)**2-1
    return rho**2/2*(Vb2*radial_e/rho-curvature*angular_e(rho)/rho
                     -Vb2*mp.diff(angular_e,rho))
previous = None
for radius in map(mp.mpf,["100","10000","1000000","100000000"]):
    value = chart_flux(radius)
    error = abs(value-M)
    if previous is not None:
        assert error < previous/8
    previous = error
    print(f"slow chart r={int(radius):9d}, CH coordinate flux={float(value):.10f}, "
          f"error={float(error):.3e}")


def check_boosted_spherical_charge():
    """Compute the linear flux on boosted cuts, and again by radial shell integration."""
    tau, gauge = sp.symbols("tau gauge")
    radial_error = ((1 + (1 - tau) * gauge) / (1 + gauge))**2 - 1
    trace_derivative = -2 * tau * gauge * (1 + gauge)
    coefficient = sp.series(radial_error - trace_derivative, gauge, 0, 3).removeO()
    assert sp.simplify(coefficient - tau * (tau + 4) * gauge**2) == 0

    angle = sp.Symbol("z", real=True)
    weight = sp.sqrt((13 - 12*angle)/5)
    exact = [sp.Rational(161, 1024)*sp.integrate(angle**j*weight, (angle, -1, 1))
             for j in (0, 1)]
    assert exact == [4991*sp.sqrt(5)/23040, -6601*sp.sqrt(5)/172800]

    exponent = mp.mpf(7) / 4
    amplitude = mp.mpf(1) / 4
    mass = mp.mpf(1)
    boost_c, boost_s = mp.mpf(13) / 5, mp.mpf(12) / 5
    delta = 2 * exponent - 3
    scale = amplitude**2 * exponent * (exponent + 4) / 2
    moments = [
        mp.quad(lambda z: z**j * (boost_c - boost_s*z)**delta, [-1, 1]) / 2
        for j in (0, 1)
    ]
    expected = [scale * moment for moment in moments]

    def areal_radius(radius):
        return radius * (1 + amplitude * radius**(-exponent))

    def old_flux(radius):
        areal = areal_radius(radius)
        bg = 1 + radius**2
        radial = bg * mp.diff(areal_radius, radius)**2 / (1 + areal**2 - 2*mass/areal) - 1
        def angular(coord):
            return (areal_radius(coord) / coord)**2 - 1
        return (radius*bg*radial - radius*angular(radius)
                - radius**2*bg*mp.diff(angular, radius)) / 2

    for cut in map(mp.mpf, (10**2, 10**4, 10**6, 10**8, 10**10)):
        cut_time = mp.sqrt(1 + cut**2)

        def boosted_integrand(z, index):
            old_time = boost_c*cut_time + boost_s*cut*z
            radius = mp.sqrt(old_time**2 - 1)
            shift = amplitude * radius**(-exponent)
            areal = radius * (1 + shift)
            radial_scale = old_time * (1 + (1 - exponent)*shift)
            radial = radial_scale**2 / (1 + areal**2 - 2*mass/areal) - 1
            angular = (1 + shift)**2 - 1
            angular_s = -2 * exponent * shift * (1 + shift) * old_time / radius
            normal_cos = (boost_c*cut + boost_s*cut_time*z) / radius
            if index == 0:
                potential, derivative, offset = cut_time, cut, -boost_c
            else:
                potential, derivative, offset = cut*z, cut_time*z, boost_s
            old_derivative = (old_time*potential + offset) / radius
            normal_part = 2*potential*(old_time*(radial-angular)/radius - angular_s)
            normal_part -= (radial - angular)*old_derivative
            return normal_cos*normal_part + (radial + angular)*derivative

        frame_charge = [
            cut**2 * mp.quad(lambda z: boosted_integrand(z, j), [-1, 1]) / 8
            for j in (0, 1)
        ]
        energy = boost_c*frame_charge[0] + boost_s*frame_charge[1]
        axial = boost_s*frame_charge[0] + boost_c*frame_charge[1]

        def tilted_radius(z):
            denominator = boost_c**2 - (boost_s*z)**2
            root = mp.sqrt(cut_time**2 - denominator)
            return (cut_time*boost_s*z + boost_c*root) / denominator

        shell_energy = mp.quad(lambda z: old_flux(tilted_radius(z)), [-1, 1]) / 2

        def axial_shell(radius):
            old_time = mp.sqrt(1 + radius**2)
            z_min = (boost_c*old_time - cut_time) / (boost_s*radius)
            return (1 - z_min**2) * (radius/old_time) * mp.diff(old_flux, radius) / 4

        bounds = [boost_c*cut - boost_s*cut_time, cut, boost_c*cut + boost_s*cut_time]
        shell_axial = mp.quad(axial_shell, bounds)
        assert max(abs(shell_energy-energy), abs(shell_axial-axial)) < mp.mpf("1e-36")
        scaled = [(energy - mass)*cut**delta, axial*cut**delta]
        print(f"spherical boosted cut T={int(cut):9d}, charges=({float(frame_charge[0]):.10f}, "
              f"{float(frame_charge[1]):.10f}), rest-component errors times sqrt(T)="
              f"({float(scaled[0]):.10f}, {float(scaled[1]):.10f})")
    assert max(abs(value-limit) for value, limit in zip(scaled, expected)) < mp.mpf("1e-9")
    assert abs(mp.sqrt(frame_charge[0]**2 - frame_charge[1]**2) - mass) < mp.mpf("0.0001")
    print(f"angular moment predictions=({float(expected[0]):.10f}, {float(expected[1]):.10f}); "
          "independent radial shell fluxes agree.")


with mp.workdps(80):
    check_boosted_spherical_charge()
