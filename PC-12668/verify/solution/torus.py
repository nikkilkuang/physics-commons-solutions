"""Two independent formulations of the smooth two-axis horizon equations."""
from math import cosh, exp, log, sinh

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import sympy as sp


def check_identities():
    u, v, s, a = sp.symbols('u v s a', real=True)
    U = -8*sp.exp(-3*u) + 6*sp.exp(-4*u) + 12*s*sp.exp(-2*u) + 36*a*sp.exp(-6*u)
    vd = 2*sp.exp(2*v)*U
    ud = -sp.exp(2*v)*sp.diff(U,u)/3
    f, g = 2*v-3*u, 2*v-4*u
    es, ea = sp.exp(2*f-g), sp.exp(3*g-2*f)
    assert sp.simplify(2*vd-3*ud - (-8*sp.exp(f)+24*s*es-72*a*ea)) == 0
    assert sp.simplify(2*vd-4*ud - (-8*sp.exp(g)+16*s*es-144*a*ea)) == 0
    m, n = sp.symbols('m n')  # m=v', n=u'
    assert sp.expand((2*m-3*n)**2-3*(2*m-4*n)**2/4-(m*m-3*n*n)) == 0
    assert sp.simplify(2*m*vd-6*n*ud-2*sp.exp(2*v)*(2*m*U+n*sp.diff(U,u))) == 0
    # Reconstruct all independent five-dimensional mixed Ricci eigenvalues
    # in the physical metric; impose the Hamiltonian constraint only at the end.
    inv_length2 = sp.exp(2*u-2*v)
    first = [n/2, -n+(m-1)/2, -n+(m+1)/2]
    second = [ud/2,-ud+vd/2,-ud+vd/2]
    radial = [-inv_length2*(dd + d*d - (m-n)*d) for d,dd in zip(first,second)]
    ka, kb, kc = radial
    aa = -4*sp.exp(-u)-inv_length2*first[0]**2
    ab, ac, bc = [-inv_length2*first[i]*first[j] for i,j in ((0,1),(0,2),(1,2))]
    ric = [ka+aa+ab+ac,2*ka+kb+kc,kb+2*ab+bc,kc+2*ac+bc]
    field2 = -6*sp.exp(-2*u)
    fibre = 2*field2/3-a*field2**2-4*s
    angle = -field2/3+a*field2**2-4*s
    for actual, expected in zip(ric,[fibre,angle,angle,angle]):
        reduced = sp.expand(actual-expected).subs(m*m,1+3*n*n+2*sp.exp(2*v)*U)
        assert sp.simplify(reduced) == 0
    p, k = sp.symbols('p k', positive=True)
    factor = 2*(k-p)*(p-1/k)/(k-1/k)**2
    def integral(power):
        prim = sp.integrate(sp.expand(factor*p**power),p)
        return sp.factor(prim.subs(p,1/k)-prim.subs(p,k))
    i_s, i_a = integral(1), integral(-7)
    X = (k-1/k)**2/2
    assert sp.factor(i_s+(k**2-k**-2)/6) == 0
    assert sp.factor(i_a-i_s*(1+4*X/5)) == 0
    print("Liouville equations, constraint, full 5D Ricci equations and projected source verified.")


def shoot(t, epsilon, S, A, extent, tol, coordinates, axis_values=False):
    s, a = epsilon*S, epsilon*A
    if coordinates == 'uv':
        def ode(x, y):
            u, v, up, vp, integ = y
            ef, eg = exp(2*v-3*u), exp(2*v-4*u)
            es, ea = exp(2*v-2*u), exp(2*v-6*u)
            upp = -8*ef+8*eg+8*s*es+72*a*ea
            vpp = -16*ef+12*eg+24*s*es+72*a*ea
            return [up,vp,upp,vpp,up*(S*es+9*A*ea)]
        initial = [2*t,-extent+3*t,0.,1.,0.]
    else:
        def ode(x, y):
            f, g, fp, gp = y
            es, ea = exp(2*f-g), exp(3*g-2*f)
            return [fp,gp,-8*exp(f)+24*s*es-72*a*ea,-8*exp(g)+16*s*es-144*a*ea]
        initial = [-2*extent,-2*(extent+t),2.,2.]
    ans = solve_ivp(ode,(-extent,extent),initial,method="DOP853",atol=tol/20,rtol=tol)
    assert ans.success, ans.message
    y = ans.y[:,-1]
    if coordinates == 'uv':
        if axis_values:
            return 2*t, y[0]
        return y[4]
    return (y[2]-y[3])/epsilon


def run():
    check_identities()
    S, A = 1., -10/171
    limiting_t = log(2)
    def projection(t):
        return -sinh(2*t)/3*(S+9*A*(1+.8*(cosh(2*t)-1)))
    for t in (.24, limiting_t, 1.02):
        integral = shoot(t,0.,S,A,22.,3e-13,'uv')
        assert abs(integral-projection(t)) < 2e-11
    print('S=1, A=-10/171, limiting t=log(2)')
    for eps in (0.004,0.002,0.001,0.0005):
        args = (eps,S,A)
        def root(extent,tol,form):
            return brentq(lambda t:shoot(t,*args,extent,tol,form),.45,.95,xtol=1e-12)
        t = root(20.,3e-13,'uv')
        truncation = abs(t-root(16.,2e-12,'uv'))
        direct = abs(t-root(22.,2e-13,'fg'))
        print(f'eps={eps:.4g} t={t:.10f} k={exp(t):.10f} '
              f'window/tolerance change={truncation:.2g} independent shooting difference={direct:.2g}')
        assert truncation < 5e-9 and direct < 2e-8


if __name__ == '__main__':
    run()
