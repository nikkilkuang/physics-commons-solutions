"""Solve the same smooth non-manufactured forcing with and without subtraction.

The first solver shoots the original forced regular equation. The second
uses two homogeneous Green columns of the log-radial equation and integrates
the residual of the constant and cubic particulars. No exterior field or
horizon amplitude is prescribed. Both impose future radiation conditions.
"""
from math import factorial

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import exp1, expit, hyp1f1

from verify_scattering import angular_L2, jost


XM = 1.1


def advance(rhs, start, end, data):
    shot = solve_ivp(rhs, (np.log(start), np.log(end)), data, method='DOP853',
                     rtol=9e-13, atol=2e-15)
    if not shot.success:
        raise ArithmeticError(shot.message)
    return shot.y[:, -1]


def regular_model(d, quadrature, m=1, ell=1):
    w = (m+d)/2
    lam = angular_L2(m, ell, w, 1, 33 if quadrature else 30, quadrature)
    power = -.5-2j*w
    gamma = .25+2j*w+2*w*d-lam
    linear = 2*w*(2*w+1j)
    return w, lam, power, gamma, linear


def original_shot(d, start_scale, outer):
    w, lam, power, gamma, linear = regular_model(d, False)
    xt = abs(d)/start_scale

    def start(ground, forced):
        series = [complex(ground)]
        for j in range(20):
            row = (j*j+2*power*j+gamma)*series[j]
            if j >= 1:
                row += linear*xt*series[j-1]
            if j >= 2:
                row += w*w*xt**2*series[j-2]
            rhs = (-xt)**j/factorial(j) if forced else 0
            series.append(xt*(row-rhs)/(2j*d*(j+1)))
        return sum(series), sum(j*a for j,a in enumerate(series))

    def rhs(forced):
        def vector(y, state):
            x = np.exp(y)
            u, du = state
            second = -(2*power-2j*d/x)*du-(gamma+linear*x+(w*x)**2)*u
            return du, second + (np.exp(-x) if forced else 0)
        return vector

    left = advance(rhs(False), xt, XM, start(1, False))
    part_left = advance(rhs(True), xt, XM, start(0, True))
    part_right = advance(rhs(True), outer, XM, (0j, 0j))
    right = jost(1, None, 1, 1, 1, lam, False, np.log(XM), 5.1, 18,
                 frequency_pair=(w,-d))
    right[1] -= (power-1j*d/XM)*right[0]
    coefficients = np.linalg.solve(np.column_stack((left, -right)),part_right-part_left)
    v, dv = part_left+coefficients[0]*left
    prefactor = np.exp(power*np.log(XM)+1j*d/XM)
    return prefactor*np.array([v, dv+(power-1j*d/XM)*v])


def cutoff_jets(x, scale):
    """Value and first two ordinary derivatives, with a flat transition."""
    v = 4*x/scale-1
    if v <= 0:
        return 1., 0., 0.
    if v >= 1:
        return 0., 0., 0.
    z = 1/(1-v)-1/v
    p, q = expit(z), expit(-z)
    zp = (1/(1-v)**2+1/v**2)*4/scale
    zpp = (2/(1-v)**3-2/v**3)*(4/scale)**2
    return q, -p*q*zp, -p*q*((q-p)*zp*zp+zpp)


def subtracted_green(d, start_scale, outer, m=1, ell=1, quartic=False):
    w, lam, power, gamma, linear = regular_model(d, True, m, ell)
    xt = abs(d)/start_scale
    rho = abs(d)/np.hypot(1, d)
    a0 = 1/gamma
    a2 = (linear*a0+1)/(4j*d)
    a3 = ((4+4*power+gamma)*a2+w*w*a0-.5)/(6j*d)
    if quartic:
        a4 = ((9+6*power+gamma)*a3+linear*a2+1/6)/(8j*d)
        residual_poly = {4: -((16+8*power+gamma)*a4+linear*a3+w*w*a2),
                         5: -(linear*a4+w*w*a3), 6: -w*w*a4}
        first_order = 4
    else:
        a4 = 0.
        residual_poly = {3: -((9+6*power+gamma)*a3+linear*a2),
                         4: -(linear*a3+w*w*a2), 5: -w*w*a3}
        first_order = 3

    def source(x):
        if x <= rho/4:
            exp_remainder = ((-x)**first_order*hyp1f1(1,first_order+1,-x)
                             /factorial(first_order))
            val = exp_remainder+sum(c*x**j for j,c in residual_poly.items())
        else:
            q0, q1, q2 = cutoff_jets(x, 1.)
            h0, h1, h2 = cutoff_jets(x, rho)
            p0 = a2*x*x+a3*x**3+a4*x**4
            p1 = 2*a2*x+3*a3*x*x+4*a4*x**3
            p2 = 2*a2+6*a3*x+12*a4*x*x
            v = a0*q0+h0*p0
            dv = a0*q1+h0*p1+h1*p0
            ddv = a0*q2+h0*p2+2*h1*p1+h2*p0
            val = (np.exp(-x) - x*x*ddv - ((1+2*power)*x-2j*d)*dv
                   - (gamma+linear*x+(w*x)**2)*v)
        return np.exp(power*np.log(x)+1j*d/x)*val

    # The omitted part of the inner integral is the boundary Wronskian
    # of a regular particular solution. Its free constant drops out.
    terms = [0j]
    for j in range(21):
        src = (((-1)**j/factorial(j)+residual_poly.get(j,0))*xt**j
               if j>=first_order else 0)
        lhs = (j*j+2*power*j+gamma)*terms[j]
        if j>=1:
            lhs += linear*xt*terms[j-1]
        if j>=2:
            lhs += (w*xt)**2*terms[j-2]
        terms.append(xt*(lhs-src)/(2j*d*(j+1)))
    pref = np.exp(power*np.log(xt)+1j*d/xt)
    part = pref*sum(terms)
    dpart = pref*sum((j+power-1j*d/xt)*a for j,a in enumerate(terms))

    def column(end, x):
        return jost(m,None,1,end,end,lam,True,np.log(x),6.7,20,frequency_pair=(w,-d))

    def rhs(sign):
        def vector(y, state):
            x = np.exp(y)
            k = w*x+2*w+d/x
            return (state[1], -(k*k-lam+2j*(w*x-d/x))*state[0],
                    sign*state[0]*source(x))
        return vector

    h, dh = column(-1, xt)
    left = np.array([h, dh, h*dpart-dh*part])
    stops = [xt, rho/4, rho/2, .25, .5, XM]
    for start,end in zip(stops,stops[1:]):
        left = advance(rhs(1), start, end, left)
    right = advance(rhs(-1), outer, XM, [*column(1,outer),0j])
    wr = left[0]*right[1]-left[1]*right[0]
    return (right[:2]*left[2]+left[:2]*right[2])/wr


def regular_wronskian(d, start_scale, outer, m, ell):
    """Integrate the original source via a Wronskian in regular coordinates.

    With a positive Frobenius index, the particular and homogeneous direct
    shots can both be huge at the observation. The bilinear Wronskian of
    these shots is obtained from its scalar differential equation instead.
    This method starts the full source at the inner boundary without either
    of the cutoff subtractions used in subtracted_green.
    """
    w, lam, power, gamma, linear = regular_model(d, False, m, ell)
    xt = abs(d)/start_scale
    columns = []
    for ground, forced in ((1, False), (0, True)):
        terms = [complex(ground)]
        exp_term = 1.
        for j in range(23):
            row = (j*j+2*power*j+gamma)*terms[j]
            if j >= 1:
                row += linear*xt*terms[j-1]
            if j >= 2:
                row += (w*xt)**2*terms[j-2]
            source_term = exp_term if forced else 0.
            terms.append(xt*(row-source_term)/(2j*d*(j+1)))
            exp_term *= -xt/(j+1)
        columns.append((sum(terms), sum(k*a for k,a in enumerate(terms))))
    (vl, dvl), (vp, dvp) = columns

    def pref(x):
        return np.exp(power*np.log(x)+1j*d/x)

    def homogeneous(x, v, dv):
        return -(2*power-2j*d/x)*dv-(gamma+linear*x+(w*x)**2)*v

    def left_ode(y, state):
        x = np.exp(y)
        v, dv, _ = state
        return dv, homogeneous(x,v,dv), pref(x)**2*v*np.exp(-x)

    boundary = pref(xt)**2*(vl*dvp-dvl*vp)
    v, dv, integral = advance(left_ode, xt, XM, [vl, dvl, boundary])
    def physical(v, dv):
        return pref(XM)*np.array([v, dv+(power-1j*d/XM)*v])
    left = physical(v, dv)
    right = jost(m,None,1,1,1,lam,False,np.log(XM),4.8,18,frequency_pair=(w,-d))

    def right_ode(y,state):
        x = np.exp(y)
        return state[1], homogeneous(x,*state)+np.exp(-x)

    particular = physical(*advance(right_ode, outer, XM, (0j,0j)))
    def wr(a, b):
        return a[0]*b[1]-a[1]*b[0]
    return (right*integral-left*wr(right,particular))/wr(left,right)


def main():
    print('Fixed forcing g(x)=exp(-x), spin=m=ell=1, observation x=1.1')
    for d in (-1e-3,1e-3,-1e-6,1e-6,-1e-9,1e-9):
        raw = original_shot(d, 134., 55.)
        sub = subtracted_green(d, 171., 60.)
        error = np.linalg.norm(raw-sub)/(1+np.linalg.norm(sub))
        print(f'd={d:+.0e}, U={sub[0]:+.9g}, |U|={abs(sub[0]):.8g}, '
              f'value/derivative discrepancy={error:.3e}')
        assert error < 2e-6
    for d in (-1.e-5,1.e-5):
        slopes=[]
        for method,step,t0,outer in ((original_shot,7e-5,143.,58.),
                                     (subtracted_green,1.3e-4,160.,63.)):
            # d=2 omega-m, so the symmetric denominator is step*|d| in omega.
            delta = step*abs(d)
            slopes.append(abs(d)*(method(d+delta,t0,outer)-method(d-delta,t0,outer))/delta)
        diff = np.linalg.norm(slopes[0]-slopes[1])/(1+np.linalg.norm(slopes[0]))
        print(f'd={d:+.0e}, |d| |partial_omega U|={abs(slopes[1][0]):.8g}, '
              f'derivative discrepancy={diff:.3e}')
        assert diff < 3e-5
    print('Additional fixed-source angular channels, including the common zero')
    left_static = -np.expm1(-XM)*XM**-1.5
    right_static = XM**1.5*(np.exp(-XM)*(XM**-2-XM**-1)+exp1(XM))/2
    static = np.array([-(left_static+right_static)/3,(left_static-right_static)/2])
    inner = quad(lambda x:np.exp(-x),0,XM)[0]
    outer = quad(lambda x:x**-3*np.exp(-x),XM,np.inf,epsabs=5e-15)[0]
    assert abs(static[0]+(XM**-1.5*inner+XM**1.5*outer)/3) < 1e-13
    for m,ell,d in ((0,1,1e-4),(0,1,1e-8),(1,2,-1e-6),(1,2,1e-6),(6,6,-1e-4)):
        a = regular_wronskian(d, 151., 63., m, ell)
        b = subtracted_green(d, 184., 59., m, ell)
        difference = np.linalg.norm(a-b)/(1+np.linalg.norm(b))
        print(f'm={m}, ell={ell}, d={d:+.0e}, |U|={abs(b[0]):.8g}, '
              f'original Wronskian vs subtracted Green discrepancy={difference:.3e}')
        assert difference < 3e-6
        if m == 0:
            distance = np.linalg.norm(b-static)
            print(f'  static U={static[0]:.12g}, distance of (U,U_y) to static={distance:.3e}')
            assert distance < 2*abs(d)


if __name__ == '__main__':
    main()
