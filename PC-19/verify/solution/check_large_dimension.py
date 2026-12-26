"""Exact identities and independent numerical checks of the large-dimension limit."""
from math import exp, log, pi, sinh, sqrt, tanh

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp


def exact_checks():
    v, k, a, r, t, S = sp.symbols("v k a r t S", positive=True)
    F = (1-a)*(1+k*a)
    den = 1+k*a*a*r*r
    Q = ((v-k*a*a*r*r)*(1-t*r)+2*F*r*r)/den
    da = -2*F*a*r/den
    dy = (v-k*a*a*r*r)*(a-t*a*r)/den
    check = lambda expression: sp.factor(expression) == 0
    assert check((dy-r*da)/a-Q)
    Z = a/F
    assert check(sp.diff(Z,a)*da/Z+2*(1+k*a*a)*r/den)
    assert check(sp.diff(Z,a)*a*F/(1+k*a*a)-Z)
    assert check(Q.subs(r,2/t)*den.subs(r,2/t)+v-4*k*a*a/t**2-8*F/t**2)

    X, Y, T, alpha, b, E1, E2 = sp.symbols("X Y T alpha b E1 E2")
    x, y = alpha*X, sp.sqrt(v)*alpha*Y
    scaled1 = 2*(1+x)*(1-k*x)*y/(1+k*y*y)/(sp.sqrt(v)*alpha)
    scaled2 = (v-k*y*y)*(T*y/sp.sqrt(v)-x)/(1+k*y*y)/(v*alpha)
    assert check(scaled1-2*Y*(1+x)*(1-k*x)/(1+k*v*alpha**2*Y**2))
    assert check(scaled2-(1-k*alpha**2*Y**2)*(T*Y-X)/(1+k*v*alpha**2*Y**2))
    H = 1-S**2
    flux = 2*H*Y+2*S*X
    assert check(sp.diff(flux,S)+sp.diff(flux,X)*(2*Y+E1)
                 +sp.diff(flux,Y)*(S*Y-X+E2)-S*flux-2*H*E2-2*S*E1)

    # b=1/v, alpha=j*b, at fixed j. The coefficient is affine in the two scales.
    j = sp.symbols("j", positive=True)
    subs = {v:1/b,k:2*b/(1-b),alpha:j*b,T:S-b*S**3/3}
    assert check(sp.diff(sp.cancel(scaled1.subs(subs,simultaneous=True)),b).subs(b,0)-2*j*X*Y)
    assert check(sp.diff(sp.cancel(scaled2.subs(subs,simultaneous=True)),b).subs(b,0)+S**3*Y/3)
    integrand = (2*H*(-S**3/3)+2*S*2*j*H)*(-S)
    integral = sp.integrate(sp.expand(integrand)*sp.exp(-S*S/2),(S,-sp.oo,0))
    assert check(integral/2-2*sp.sqrt(2*sp.pi)*(j-1))

    x, U = sp.symbols("x U",real=True)
    flow = {S:1+2*U**2,x:2*(1+x)*U,U:S*U-x}
    dtau = lambda f: sum(sp.diff(f,var)*speed for var,speed in flow.items())
    B = (1+x)**(-sp.Rational(1,2))
    f1 = S-2*U
    assert check(dtau(B)/B+U)
    assert check(-2*dtau(dtau(B))/B+dtau(f1)-1)
    assert check((1-dtau(B)**2)/B**2-dtau(dtau(B))/B+f1*dtau(B)/B-1)
    # The cap with p=1 has the flat Gaussian soliton as its incoming limit.
    u_flat = (S+sp.sqrt(S*S+8))/4
    identity = (1+2*u_flat**2)*sp.diff(u_flat,S)-(S*u_flat-u_flat**2+1)
    assert sp.simplify(identity) == 0
    print("Outer Riccati, amplitude and barrier identities, Hermite flux and Gaussian moment: exact.")
    print("Both limiting soliton equations and the explicit Euclidean cap: exact.")


def shape_center(d, p):
    """Integrate the Riccati variables from the left end and (H1) from s=-1."""
    v = d+1
    k = 2/d
    a0 = 4*d/((d+2)*(d-1))
    b0 = (d-1)*(2*p*p-a0)/(d+1)
    pole_r = 1e-7
    a_start = 1-a0*pole_r
    log_z = log(a_start/(a0*pole_r*(1+k*a_start)))
    r_start = (1+b0*pole_r)/a_start

    def invert(h):
        if h >= 0:
            inverse = exp(-h)
            chord = inverse+1-k
            a = 2/(chord+np.hypot(chord,2*sqrt(k)))
            return a, a*inverse
        Z = exp(h)
        chord = 1+(1-k)*Z
        F = 2/(chord+np.hypot(chord,2*sqrt(k)*Z))
        return Z*F, F

    def outer(s, values):
        h, r = values
        a, F = invert(h)
        den = 1+k*a*a*r*r
        return (-2*(1+k*a*a)*r/den,
                ((v-k*a*a*r*r)*(1+tanh(s)*r)+2*F*r*r)/den)

    opts = dict(method="Radau",rtol=2e-10,atol=4e-13)
    sol = solve_ivp(outer,(log(p)+0.5*log(pole_r),-1),(log_z,r_start),max_step=.25,**opts)
    assert sol.success
    h, r = sol.y[:,-1]
    xi = exp(h)/sinh(1)**2
    a, _ = invert(h)
    alpha = xi/v

    def center(S, values):
        X, Y = values
        den = 1+k*v*alpha**2*Y*Y
        return (2*Y*(1+alpha*X)*(1-k*alpha*X)/den,
                (1-k*alpha**2*Y*Y)*(sqrt(v)*tanh(S/sqrt(v))*Y-X)/den)

    sol = solve_ivp(center,(-sqrt(v),0),(-a/alpha,a*r/(sqrt(v)*alpha)),**opts)
    assert sol.success
    X,Y = sol.y[:,-1]
    return np.array([alpha*X, sqrt(v)*alpha*Y]), xi


def distance_center(d,p):
    """Integrate the two sphere equations in physical distance in units of p."""
    lam = (d+2)*p*p
    b2 = (1-lam)/(2*(d+1))
    a3 = -(lam+4*b2)/(6*d)
    t0 = 2e-5

    def rhs(t,state):
        a, ap, b, bp = state
        return (ap, (d-1)*(1-ap)*(1+ap)/a-2*ap*bp/b-lam*a,
                bp, (1-bp*bp)/b-d*ap*bp/a-lam*b)

    def event(t, state):
        a, ap, b, bp = state
        return d*ap*b+2*bp*a

    event.terminal = True
    event.direction = -1
    sol = solve_ivp(rhs,(t0,pi/p),(t0+a3*t0**3,1+3*a3*t0**2,1+b2*t0**2,2*b2*t0),
                    method="Radau",rtol=2e-11,atol=2e-14,events=event)
    assert sol.success and len(sol.y_events[0]) == 1
    a, ap, b, bp = sol.y_events[0][0]
    E = a*a/((d-1)*b*b)
    return np.array([(E-1)/(1+2*E/d), d/(d+2)*(ap/a-bp/b)/p])


def numeric_checks():
    constant = 2*sqrt(2*pi)
    for d in (100,500,2000):
        v = d+1
        scales = np.array([v,v**1.5])
        for z in (.5,1.25,2.):
            p = sqrt(z/(d+2))
            shape, _ = shape_center(d,p)
            independent = distance_center(d,p)
            error = max(abs((shape-independent)*scales))
            assert error < 3e-5, (d,z,error)
            x_scaled,y_scaled = independent*scales
            coef = y_scaled/(z*(z-1))
            assert abs(x_scaled/z-1) < .10 and abs(coef/constant-1) < .15
            print(f"d={d:4} z={z:4.2f}  v*x={x_scaled:.9g}  v^1.5*y/[z(z-1)]={coef:.9g}  "
                  f"independent scaled discrepancy={error:.2g}")
        delta = .001
        left = distance_center(d,sqrt(exp(-delta)/(d+2)))
        right = distance_center(d,sqrt(exp(delta)/(d+2)))
        slopes = (right-left)*scales/(2*delta)
        assert slopes[0] > 0 and slopes[1] > 0
        if d==2000:
            assert abs(slopes[0]-1) < .02 and abs(slopes[1]/constant-1) < .02
        print(" log-z central difference at the product", *(f"{val:.9g}" for val in slopes))

    for p in (.2,.65,1.):
        d=600
        c,_ = shape_center(d,p)
        independent = distance_center(d,p)
        assert max(abs(c-independent)) < 8e-6
        if p==1:
            assert abs(c[1]-sqrt(d/2)) < 8e-6
            assert abs(c[0]+.5) < .003
        print(f"fixed p={p:.2f}, d={d}, x={c[0]:.9g}, y/sqrt(v)={c[1]/sqrt(d+1):.9g}")
    # Tiny pole at large dimension: the fixed shifted outer amplitude can differ
    # greatly from (d+2)p^2, while the matched small-cap limit still applies.
    for d in (100,500):
        center,xi = shape_center(d,exp(-80))
        v=d+1
        print(f"p=exp(-80), d={d}, log(xi)={log(xi):.9g}, vx/xi={v*center[0]/xi:.9g}, "
              f"v^1.5*y/(xi*(1+xi))={v**1.5*center[1]/(xi*(1+xi)):.9g}")
        assert center[0] > 0 > center[1]


if __name__=="__main__":
    exact_checks()
    numeric_checks()
