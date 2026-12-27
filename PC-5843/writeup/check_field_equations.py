"""Independent, pointwise tensor checks of the explicit minimal deformation.

All coordinates and amplitudes are exact at the evaluation points. The
second derivatives needed for curvature are polarized one-dimensional
Taylor derivatives. No timelike reconstruction identity is used to evaluate
the Einstein, Maxwell--Chern--Simons, or boundary Weyl tensors.
"""
from itertools import combinations
from math import isqrt

import sympy as sp


class Jet:
    """Value and first two derivatives along a straight coordinate line."""

    def __init__(self, value, first=0, second=0):
        self.v, self.d, self.dd = map(sp.Rational, (value, first, second))

    @staticmethod
    def wrap(x):
        return x if isinstance(x, Jet) else Jet(x)

    def __add__(self, other):
        b = self.wrap(other)
        return Jet(self.v+b.v, self.d+b.d, self.dd+b.dd)

    __radd__ = __add__

    def __neg__(self):
        return Jet(-self.v, -self.d, -self.dd)

    def __sub__(self, other):
        return self+(-self.wrap(other))

    def __rsub__(self, other):
        return -self+other

    def __mul__(self, other):
        b = self.wrap(other)
        return Jet(self.v*b.v, self.d*b.v+self.v*b.d,
                   self.dd*b.v+2*self.d*b.d+self.v*b.dd)

    __rmul__ = __mul__

    def __truediv__(self, other):
        b = self.wrap(other)
        return self*Jet(1/b.v, -b.d/b.v**2, 2*b.d**2/b.v**3-b.dd/b.v**2)

    def __rtruediv__(self, other):
        return self.wrap(other)/self

    def __pow__(self, n):
        if n == 0:
            return Jet(1)
        return Jet(self.v**n, n*self.v**(n-1)*self.d,
                   n*(n-1)*self.v**(n-2)*self.d**2+n*self.v**(n-1)*self.dd)

    def sqrt(self):
        value = sp.Rational(isqrt(self.v.p), isqrt(self.v.q))
        assert value**2 == self.v and value > 0
        return Jet(value, self.d/(2*value), self.dd/(2*value)-self.d**2/(4*value**3))


def form_sum(*terms):
    return [sum(factor*form[i] for factor, form in terms) for i in range(len(terms[0][1]))]


def quadratic(dimension, *terms):
    # Symmetrized products of one-forms.
    return [sum(c*(u[i]*v[j]+u[j]*v[i])/2 for c,u,v in terms)
            for i in range(dimension) for j in range(dimension)]


def fields(direction, point, boundary=False, mode=1):
    r0, u0, cos0, sin0, eps = point
    d = len(direction)
    axes = [[Jet(int(i == j)) for j in range(d)] for i in range(d)]
    if boundary:
        dt, du, dp, dq = axes
        _, vel_u, vel_p, vel_q = direction
        r = None
    else:
        dt, dr, du, dp, dq = axes
        _, vel_r, vel_u, vel_p, vel_q = direction
        r = Jet(r0, vel_r)
    u = Jet(u0, vel_u)
    rate = mode*(12*vel_p+vel_q)
    cosine = Jet(cos0, -sin0*rate, -cos0*rate**2)
    sine = Jet(sin0, cos0*rate, -sin0*rate**2)
    a, b = sp.Rational(5, 17), sp.Rational(8, 17)
    eta = (b*(1-u)-a*u)/(a*u+b*(1-u))
    eta_u = -2*a*b/(a*u+b*(1-u))**2
    d1 = (a*(1+eta)+b*(1-eta))/2
    d2 = 1-((1+3*eta)*a+(1-3*eta)*b)/2
    G = (1-eta**2)*d1
    sigma = form_sum(((1-eta)/a, dp), ((1+eta)/b, dq))
    az = form_sum((-1/a, dp), (1/b, dq))
    unit_amp = u**(6*mode)*(1-u).sqrt()**mode/(12*mode)
    source = form_sum((-unit_amp*cosine/(2*(1-u)), du), (-unit_amp*sine, dq))
    wz = form_sum(((1-d1)/2, sigma), ((a-b)*(1-eta**2)/4, az))
    if boundary:
        shift = form_sum((1, dt), (1, wz), (eps, source))
        return quadratic(d, (1+d2,sigma,sigma), (G,az,az), (eta_u**2/G,du,du),
                         (-4,sigma,shift))
    # Appendix B of 2208.00896, with the squared radius equal to 4*r.
    L = r+((1+a+b)/3-d1)/4
    f = r/L
    t_ball = 4*r/(1+4*r)
    stress = 6*d1-a*a-b*b+a*b-2*(a+b)-1
    wmodel = form_sum((2*r-stress/(48*r),sigma), (1,wz),
                      (-(a-b)*d1*(1-eta**2)/(16*r),az))
    amplitude = t_ball**(2*mode)
    alpha = form_sum((amplitude,source),
                     (amplitude*unit_amp*cosine*b/(2*r*(1+4*r)),dr))
    shift = form_sum((1,dt), (1,wmodel), (eps,alpha))
    metric = quadratic(d, (-f**2,shift,shift), (1/(f*r*(1+4*r)),dr,dr),
                       (L*(1+4*r),sigma,sigma), (L*G,az,az), (L*eta_u**2/G,du,du))
    # The potential here is the physical potential divided by sqrt(3).
    potential = form_sum((f/2,shift), (-(1+6*r-(a+b)/2)/6,sigma),
                         (-(a-b)*(1-eta**2)/8,az))
    return metric+potential


def derivatives(point, boundary, mode):
    d = 4 if boundary else 5
    unit = [[int(i == j) for j in range(d)] for i in range(d)]
    along = [fields(v, point, boundary, mode) for v in unit]
    value = sp.Matrix([x.v for x in along[0]])
    first = [sp.Matrix([x.d for x in row]) for row in along]
    second = [[None]*d for _ in range(d)]
    for i in range(d):
        second[i][i] = sp.Matrix([x.dd for x in along[i]])
    for i, j in combinations(range(d), 2):
        direction = [x+y for x, y in zip(unit[i], unit[j])]
        both = sp.Matrix([x.dd for x in fields(direction, point, boundary, mode)])
        second[i][j] = second[j][i] = (both-second[i][i]-second[j][j])/2
    return d, value, first, second


def tensors(point, boundary=False, mode=1):
    d, value, first, second = derivatives(point, boundary, mode)
    I = range(d)
    def metric_part(v):
        return v[:d*d,:].reshape(d,d)
    g, dg = metric_part(value), list(map(metric_part, first))
    dd = [[metric_part(v) for v in row] for row in second]
    inv = g.inv()
    # C_ijk = g_iL Gamma^L_jk.
    C = [[sp.Matrix([(dg[j][i,k]+dg[k][i,j]-dg[i][j,k])/2 for i in I])
          for k in I] for j in I]
    raised = [[inv*col for col in row] for row in C]
    def riemann(i,j,k,l):
        return ((dd[j][k][i,l]+dd[i][l][j,k]-dd[j][l][i,k]-dd[i][k][j,l])/2
                + C[i][l].dot(raised[j][k])-C[i][k].dot(raised[j][l]))
    ric = sp.Matrix(d,d,lambda j,l:sum(inv[i,k]*riemann(i,j,k,l) for i in I for k in I))
    if boundary:
        scalar = (inv*ric).trace()
        def weyl(i,j,k,l):
            pair = g[i,k]*ric[j,l]+g[j,l]*ric[i,k]-g[i,l]*ric[j,k]-g[j,k]*ric[i,l]
            return riemann(i,j,k,l)-pair/2+scalar*(g[i,k]*g[j,l]-g[i,l]*g[j,k])/6
        return [weyl(i,j,k,l) for i,j in combinations(I,2) for k,l in combinations(I,2)]

    def curl(parts):
        return sp.Matrix(d,d,lambda i,j:parts[i][d*d+j]-parts[j][d*d+i])
    em = curl(first)
    up = inv*em*inv
    norm2 = sum(up[i,j]*em[i,j] for i in I for j in I)
    assert ric+4*g-6*em*inv*em.T+norm2*g == sp.zeros(d)
    # Coordinate order (t,r,u,phi1,phi2) has opposite orientation to
    # dt wedge vol_B, since eta decreases with u and J is ASD.
    density = -sp.sqrt(-g.det())
    curl_density = []
    for m in I:
        inv_m = -inv*dg[m]*inv
        raised_m = inv*curl(second[m])*inv+inv_m*em*inv+inv*em*inv_m
        curl_density.append(density*(raised_m+(inv*dg[m]).trace()*up/2))
    for indices in combinations(I,4):
        i,j,k,l = indices
        dst = 0
        for slot, m in enumerate(indices):
            triple = tuple(v for v in indices if v != m)
            x,y = [v for v in I if v not in triple]
            dst += (-1)**slot*sp.LeviCivita(*triple,x,y)*curl_density[m][x,y]
        wedge = 2*(em[i,j]*em[k,l]-em[i,k]*em[j,l]+em[i,l]*em[j,k])
        assert dst+2*wedge == 0, (indices,dst,wedge)


if __name__ == "__main__":
    Q = sp.Rational
    for mode,point in [(1,(Q(2,5),Q(3,4),Q(3,5),Q(4,5),Q(1,7))),
                       (2,(Q(7,8),Q(5,9),Q(5,13),Q(-12,13),Q(-2,9)))]:
        tensors(point,mode=mode)
    print("All 25 Einstein and five Maxwell--Chern--Simons components vanish "
          "at each of two independent exact interior test points.")
    bpoint = (0,Q(3,4),Q(1),Q(0))
    vacuum = tensors((*bpoint,0), boundary=True)
    assert all(v == 0 for v in vacuum)
    # Each all-lower boundary Weyl component is polynomial of degree at most
    # ten in epsilon: the inverse metric has degree at most two by the time
    # coframe change, while the metric and its derivatives have degree one.
    # Exact Lagrange differentiation tests the separate Christoffel calculation.
    e = sp.Symbol("epsilon")
    nodes = range(-5, 6)
    for mode in [1, 2]:
        samples = [(k,tensors((*bpoint,k), boundary=True, mode=mode)[9]) for k in nodes]
        slope = sp.interpolate(samples,e).diff(e).subs(e,0)
        assert slope == -Q(612,23)*Q(729,8192)**mode
    print("Two boundary Weyl slopes from exact polynomial interpolation agree "
          "with the separate linearized-curvature formula.")
