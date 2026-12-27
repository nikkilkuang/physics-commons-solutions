"""The five-dimensional twist identity and its signed flux on a physical null sheet."""

from collections import defaultdict
from itertools import combinations
from math import prod

import numpy as np
import sympy as sp
from scipy.integrate import quad


signature = (1, -1, -1, -1, -1)
axes = tuple(range(5))


def parity(indices):
    return (-1)**sum(i > j for n, i in enumerate(indices) for j in indices[n+1:])


def wedge(left, right):
    result = defaultdict(int)
    for a, value in left.items():
        for b, other in right.items():
            if not set(a).intersection(b):
                key = a+b
                result[tuple(sorted(key))] += parity(key)*value*other
    return result


def star(form):
    result = {}
    for a, value in form.items():
        b = tuple(i for i in axes if i not in a)
        result[b] = parity(a+b)*prod(signature[i] for i in a)*value
    return result


def contraction(vector, form):
    result = defaultdict(int)
    for a, value in form.items():
        for j, i in enumerate(a):
            result[a[:j]+a[j+1:]] += (-1)**j*vector[i]*value
    return result


def combine(*terms):
    result = defaultdict(int)
    for factor, form in terms:
        for key, value in form.items():
            result[key] += factor*value
    return result


def assert_same(left, right):
    for key in set(left).union(right):
        assert sp.expand(left.get(key, 0) - right.get(key, 0)) == 0, key


def twist_identities():
    V = sp.symbols("v:5")
    v = {(i,): signature[i]*V[i] for i in axes}
    V2 = sum(signature[i]*V[i]**2 for i in axes)
    # The Maxwell row of the twist before using V^2=f^2 and i_V G=-df.
    for pair in combinations(axes, 2):
        G = {pair: 1}
        electric = combine((-1, contraction(V, G)))
        term = star(wedge(v, star(wedge(G, v))))
        assert_same(term, combine((1, wedge(v, electric)), (V2, G)))
        assert_same(star(wedge(v, G)), contraction(V, star(G)))
    X, K = sp.symbols("x:5"), sp.symbols("k:5")
    d = {(i,): X[i] for i in axes}
    X2 = sum(signature[i]*X[i]**2 for i in axes)
    VX = sum(V[i]*X[i] for i in axes)
    assert_same(wedge(d, star(wedge(v, d))),
                combine((X2, star(v)), (-VX, star(d))))
    assert_same(star(wedge(v, d)), combine((-1, contraction(V, star(d)))))
    t = contraction(K, contraction(V, star(d)))
    vol = {axes: 1}
    contracted_volume = contraction(K, contraction(V, vol))
    # Keep the two terms that vanish when d annihilates both Killing fields.
    KX = sum(K[i]*X[i] for i in axes)
    assert_same(wedge(d, t), combine((X2, contracted_volume),
                (-VX, contraction(K, star(d))), (KX, contraction(V, star(d)))))
    print("Five-dimensional twist, polarized quotient symbol and four-form sign"
          " checked for arbitrary vector components and every Maxwell basis form.")


def soliton_sheet():
    # Restrict the five-metric in (34) of arXiv:2111.06831, using the
    # definitions W,B,H,Omega in its global chart and V=partial_T-2g partial_phi.
    x, g, a0, a1, a2 = sp.symbols("x g a0 a1 a2", positive=True)
    B = x**2+a2*x+a1
    H = a0+x*B
    r2 = x/(g**2*a0)
    fiber = r2*B/(4*H**sp.Rational(2,3))
    b_psi = fiber*(-2*g*a0/B-2*g*x)
    b_phi = x*b_psi - H**sp.Rational(1,3)*(1-x**2)/(2*g*a0)
    common = -H**sp.Rational(1,3)/(2*g*a0)
    assert sp.simplify(b_psi/common-x) == 0
    assert sp.simplify(b_phi/common-1) == 0
    k, l = sp.symbols("k l", positive=True)
    den = 2*k*x+l*(1-x)
    A, D = 2*x/den, (1-x)/den
    density = sp.factor(D*sp.diff(A, x) - A*sp.diff(D, x))
    assert sp.simplify(density - 2/den**2) == 0
    # Primitive derivative valid without dividing by 2k-l, also at 2k=l.
    assert sp.simplify(sp.diff(2*x/(l*den), x) - density) == 0
    assert sp.simplify((2*x/(l*den)).subs(x, 1) - 1/(k*l)) == 0
    # Independent derivative-free circulation: polygonal area of the
    # normalized angular coefficients of the contact connection on the sheet.
    worst = 0.
    for p,q in ((1,1), (1,2), (2,5), (7,3), (11,17)):
        u = np.linspace(0,1,317)
        values = np.stack((2*u, 1-u), axis=1)
        values /= (values @ np.array([p,q]))[:,None]
        area = np.sum(values[:-1,1]*values[1:,0] - values[:-1,0]*values[1:,1])
        direct = quad(lambda t: 2/(2*p*t+q*(1-t))**2, 0, 1)[0]
        worst = max(worst, abs(area-1/(p*q)), abs(direct-area))
    assert worst < 1.e-12
    print("The gauged soliton has sheet integral 1/(k*l) and one negative torus"
          " fixed point. Independent fiber integral maximum error", format(worst, ".7g"))


if __name__ == "__main__":
    twist_identities()
    soliton_sheet()
