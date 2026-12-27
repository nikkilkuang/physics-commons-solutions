"""Dense exceptional spherical data and exact nonlinear STU component tests."""

from itertools import combinations
from math import factorial

import sympy as sp

from check_field_equations import Jet, form_sum, quadratic


def general_identities():
    a, b, y, r, c1, c2 = sp.symbols("a b y r c1 c2", real=True)
    h = a-b
    D1 = (a+b+h*y)/2
    D2 = 1-(a+b+3*h*y)/2
    D3 = 1-2*D2+a*b-a*a-b*b-c1
    G = (1-y*y)*D1
    S = 1+a+b
    kappa2 = (-9*a*a*b*b+6*a*b*S**2-S**3*(a+b-sp.Rational(1, 3))
              +4*c2/3-2*c1*(a*a+b*b-a*b+c1/2-1))
    baseline = kappa2/48**2
    Y = D2+12*r
    L3 = (Y**3+3*c1*Y+c2)/12**3
    assert sp.factor(L3.subs(r, 0)-D3**2/48**2-h*h*G/16**2-baseline) == 0
    P = 1-a-b-a*b+a*a+b*b+c1
    drift = sp.Matrix([a*(P+3*h), b*(P-3*h)])/96
    sigma = sp.Matrix([(1-y)/a, (1+y)/b])
    az = sp.Matrix([-1/a, 1/b])
    assert sp.factor(sigma.dot(drift)+D3/48) == 0
    assert sp.factor(az.dot(drift)+h/16) == 0
    AA1 = ((D2**2+c1)/96-2*baseline+D3**2/1152
           +(1-D1)*D3/96+h*h*(1-y*y)/64)
    assert sp.factor(AA1.diff(y)) == 0
    # In the radial double-pole bracket multiply by A^2 before expanding.
    Uat = ((2*r**2+(1-D1)*r/2-D3/48)*sigma.dot(drift)
           +(h/16)*(1-4*r/D1)*(-G)*az.dot(drift))
    bracket = (L3*(baseline/(1+4*r)+(1+4*r)*sigma.dot(drift)**2
                   +G*az.dot(drift)**2)-(baseline+AA1*r+Uat)**2)
    assert sp.factor(bracket.subs(r, 0)) == 0
    assert sp.factor(bracket.diff(r).subs(r, 0)) == 0
    ki, kj = sp.symbols("ki kj")
    res = (D2+kj)*(D2-ki-kj)/144+h*(h*(1-y*y)/4+(2-a-b-ki)*y/6)/16
    assert sp.factor(res.diff(y)) == 0
    time_margin = ((1+4*r)*L3-(2*r*r+(1-D1)*r/2-D3/48)**2
                   -(1+4*r)*G*h*h*(1-4*r/D1)**2/256)
    Q = S**3+3*c1*S+c2-27*a*b
    expected = baseline+Q*r/432+a*b*(1-D1)*r*r/(4*D1)+a*b*r**3/D1
    assert sp.factor(time_margin-expected) == 0
    assert sp.factor(4*Q/3-kappa2-(S**2-3*a*b+c1)**2+36*a*b) == 0
    v = {a: sp.Rational(23, 41), b: sp.Rational(26, 41),
         c1: -sp.Rational(27, 41**2), c2: 0}
    assert kappa2.subs(v) == sp.Rational(27639, 2825761)
    assert sp.factor((6*drift[0]+drift[1]).subs(v)) == 0
    assert ((6*a+b)/2).subs(v) == 2
    assert sp.Rational(2*factorial(5), factorial(7)) == sp.Rational(1, 21)
    print("The two metric pole cancellations, Maxwell residues, four margin "
          "coefficients, and the (6,1) unequal-field example are exact.")


def coordinate_fields(direction, point, multiple, spoil):
    """Two directional derivatives of g, potentials, scalars and Maxwell densities."""
    r0, u0, c0, s0, amplitude = point
    a, b, q = [sp.Rational(i, 41) for i in (23, 26, 9)]
    charges = (-q, 0, q)
    h = a-b
    dt, dr, du, dp, dq = [[Jet(int(i == j)) for i in range(5)] for j in range(5)]
    r = Jet(r0, direction[1])
    u = Jet(u0, direction[2])
    eta = (b*(1-u)-a*u)/(a*u+b*(1-u))
    eta_u = -2*a*b/(a*u+b*(1-u))**2
    D1 = (a+b+h*eta)/2
    D2 = 1-(a+b+3*h*eta)/2
    D3 = 1-2*D2+a*b-a*a-b*b+q*q/3
    G = (1-eta*eta)*D1
    sigma = form_sum(((1-eta)/a, dp), ((1+eta)/b, dq))
    az = form_sum((-1/a, dp), (1/b, dq))
    omega = form_sum((2*r+(1-D1)/2-D3/(48*r), sigma),
                     (h*(4/D1-1/r)*G/16, az))
    M, N, power = 6*multiple, multiple, 2*multiple
    rate = M*direction[3]+N*direction[4]
    cosine = Jet(c0, -s0*rate, -c0*rate**2)
    sine = Jet(s0, c0*rate, -s0*rate**2)
    mag = ((4*r/(1+4*r))**power*u**(M//2)*(1-u).sqrt()**N/M)
    alpha = form_sum((mag*cosine*b/(2*r*(1+4*r)), dr),
                     (-mag*cosine/(2*(1-u)), du), (-mag*sine, dq))
    shift = form_sum((1, dt), (1, omega), (amplitude, alpha))
    electric = [12*r/(D2+k+12*r) for k in charges]
    fcube = electric[0]*electric[1]*electric[2]
    # Work with the constant multiple f(point)*g. All derivatives of f/f(point)
    # are rational here, even though f(point) itself is usually irrational.
    fratio = (fcube/fcube.v)**sp.Rational(1, 3)
    metric = quadratic(5, (-fcube/fratio, shift, shift),
                       (1/(r*(1+4*r)*fratio), dr, dr),
                       (r*eta_u**2/(G*fratio), du, du),
                       (r*(1+4*r)/fratio, sigma, sigma), (r*G/fratio, az, az))
    potentials = []
    log_scalars = []
    densities = []
    for i, (k, ui) in enumerate(zip(charges, electric)):
        field_shift = shift
        if spoil and i == 0:
            field_shift = form_sum((1, shift), (-amplitude, alpha))
        potentials.extend(form_sum((ui, field_shift), (-2*r, sigma),
                                   (-h*(1-eta*eta)/4-(2-a-b-k)*eta/6, az)))
        xi = ui/fratio
        log_scalars.append(Jet(0, xi.d/xi.v, xi.dd/xi.v-(xi.d/xi.v)**2))
        oriented_volume = 2*r*eta_u/(a*b)
        densities.append(oriented_volume*fratio*fcube.v/ui**2)
    return metric+potentials+log_scalars+densities+electric+[Jet(fcube.v)]


def check_spacetime(point, multiple, spoil=False):
    I = range(5)
    unit = [[int(i == j) for i in I] for j in I]
    samples = [coordinate_fields(line, point, multiple, spoil) for line in unit]
    vals = sp.Matrix([x.v for x in samples[0]])
    first = [sp.Matrix([x.d for x in row]) for row in samples]
    dd = [[None]*5 for i in I]
    for j in I:
        dd[j][j] = sp.Matrix([x.dd for x in samples[j]])
    for i, j in combinations(I, 2):
        line = [p+q for p, q in zip(unit[i], unit[j])]
        together = sp.Matrix([x.dd for x in coordinate_fields(line, point, multiple, spoil)])
        dd[i][j] = dd[j][i] = (together-dd[i][i]-dd[j][j])/2

    metric = lambda row: row[:25, :].reshape(5, 5)
    g = metric(vals)
    gi = g.inv()
    dg = list(map(metric, first))
    dgi = [-gi*dg[i]*gi for i in I]
    d2g = [[metric(dd[i][j]) for j in I] for i in I]
    lower = [sp.Matrix(5, 5, lambda a, b: (
             dg[i][a, b]+dg[b][a, i]-dg[a][i, b])/2) for i in I]
    christ = [gi*row for row in lower]

    def d_christ(i, j):
        return dgi[i]*lower[j]+gi*sp.Matrix(5, 5, lambda a, b: (
            d2g[i][j][a, b]+d2g[i][b][a, j]-d2g[i][a][j, b])/2)

    ricci = sp.zeros(5)
    for i, j in combinations(I, 2):
        riem = d_christ(i, j)-d_christ(j, i)+christ[i]*christ[j]-christ[j]*christ[i]
        ricci[:, j] += riem[i, :].T
        ricci[:, i] -= riem[j, :].T
    log_start, density_start, electric_start = 40, 43, 46
    electric = vals[electric_start:electric_start+3]
    fcube = vals[49]
    einstein = ricci+sp.Rational(4, 3)*sum(1/ui for ui in electric)*g
    forms, maxwell_kinetic, scalar_res = [], [], []
    for n, ui in enumerate(electric):
        start = 25+5*n
        curl = lambda row: sp.Matrix(5, 5, lambda i, j: row[i][start+j]-row[j][start+i])
        F = curl(first)
        raised = gi*F*gi
        norm = sum(F[i,j]*raised[i,j] for i in I for j in I)
        dx = sp.Matrix([first[i][log_start+n] for i in I])
        einstein -= fcube/(2*ui**2)*(F*gi*F.T-g*norm/6)+dx*dx.T/2
        hessian = sp.Matrix(5, 5, lambda i, j:
            dd[i][j][log_start+n]-dx.dot(christ[i][:, j]))
        scalar_res.append(sp.trace(gi*hessian)+fcube*norm/(2*ui**2)-4/ui)
        density = vals[density_start+n]
        derivative = []
        for i in I:
            dF = curl(dd[i])
            derivative.append(first[i][density_start+n]*raised+density*(
                gi*dF*gi+dgi[i]*F*gi+gi*F*dgi[i]))
        forms.append(F)
        maxwell_kinetic.append(derivative)
    maxwell = []
    for n in range(3):
        B, C = forms[(n+1)%3], forms[(n+2)%3]
        for indices in combinations(I, 4):
            i, j, k, l = indices
            wedge = (B[i,j]*C[k,l]-B[i,k]*C[j,l]+B[i,l]*C[j,k]
                     +B[j,k]*C[i,l]-B[j,l]*C[i,k]+B[k,l]*C[i,j])
            derivative = 0
            for slot, a in enumerate(indices):
                triple = tuple(i for i in indices if i != a)
                h, v = [i for i in I if i not in triple]
                derivative += ((-1)**slot*sp.LeviCivita(*triple, h, v)
                               *maxwell_kinetic[n][a][h, v])
            maxwell.append(derivative+wedge)
    if spoil:
        assert einstein != sp.zeros(5) and any(maxwell)
    else:
        assert einstein == sp.zeros(5)
        assert all(entry == 0 for entry in maxwell)
        assert scalar_res[0] == scalar_res[1] == scalar_res[2]


if __name__ == "__main__":
    general_identities()
    Q = sp.Rational
    points = [(Q(2, 5), Q(3, 4), Q(3, 5), Q(4, 5), Q(1, 7)),
              (Q(7, 8), Q(5, 9), Q(5, 13), Q(-12, 13), Q(-2, 9))]
    for multiple, point in enumerate(points, start=1):
        check_spacetime(point, multiple)
    check_spacetime(points[0], 1, spoil=True)
    print("All 25 Einstein, 15 Maxwell--Chern--Simons and both independent "
          "scalar components vanish exactly at both unequal-field points. "
          "Omitting the deformation in just one potential fails the control.")
