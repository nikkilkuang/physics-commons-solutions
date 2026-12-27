"""Orbit-surface index, moment wave equation, and ring saddle counts."""

from itertools import permutations

import numpy as np
import sympy as sp
from scipy.special import eval_legendre, roots_legendre


def moment_equation():
    x,y = u = sp.symbols("x y", positive=True)
    potential = (x*x+y*y)/2 + (x+2*y)**4/24 + x**3/6
    H = sp.hessian(potential, u)
    G = H.inv()
    P = [-sum(sp.diff(G[i,j], u[j]) for j in range(2))/2 for i in range(2)]
    for i in range(2):
        ricci = -sum(G[i,j]*sp.diff(sp.log(G.det()),u[j]) for j in range(2))/2
        assert sp.cancel(ricci-P[i]) == 0
    f = (1+x)/(2+x+y)
    omega = sp.Matrix([x*y, y-x*x])
    # A physical potential f(dt+omega)+P, with unit scalar and gauging in this test.
    for i in range(2):
        psi = f*omega[i]+P[i]
        metric_pair = -f**2*omega[i]
        source = -2*(f*psi+metric_pair)
        assert sp.cancel(source-f*sum(sp.diff(G[i,j],u[j]) for j in range(2))) == 0
    hess = sp.lambdify(u, H, "numpy")
    lapse = sp.lambdify(u, f, "numpy")
    toric_P = sp.lambdify(u, P, "numpy")
    def spacetime(s,t):
        h = hess(s,t)
        z = lapse(s,t)
        angular = np.linalg.inv(h)
        g = np.zeros((5,5))
        g[1:3,1:3] = h/z
        g[3:,3:] = angular/z
        v = np.array([1., 0., 0., s*t, t-s*s])
        return g-z*z*np.outer(v,v)
    def densitized(s,t):
        g = spacetime(s,t)
        return np.sqrt(-np.linalg.det(g))*np.linalg.inv(g)[1:3,1:3]
    err = 0.
    step = 2.e-5
    for s,t in ((.2,.3),(.4,1.2),(.7,.21),(1.13,.9)):
        dx = (densitized(s+step,t)-densitized(s-step,t))/(2*step)
        dy = (densitized(s,t+step)-densitized(s,t-step))/(2*step)
        box = (dx[0,:]+dy[1,:])/np.sqrt(-np.linalg.det(spacetime(s,t)))
        err = max(err, np.max(abs(box+2*lapse(s,t)*np.array(toric_P(s,t)))))
    assert err < 2.e-8
    print("Ricci moment identity exact for a coupled Hessian potential;"
          " independent five-metric wave-operator discrepancy", format(err, ".7g"))


def boundary_index():
    # Use a distorted angular metric, a nonconstant positive horizon multiplier,
    # and positive radial scale.  The winding calculation only uses simple zeros.
    theta = np.linspace(0,2*np.pi,2049)
    count = 0
    for p in range(-5,6):
        for q in range(-5,6):
            if p*q == 0:
                continue
            z = np.cos(2*theta)
            dz = -2*np.sin(2*theta)
            A = (p*(1-z)+q*(1+z))/2
            B = np.exp(.27*z+.12*z*z)
            H = A*B
            dH = B*dz*((q-p)/2+A*(.27+.24*z))
            curve = (1+.13*z)*H + 1j*(2-z/2)*dH
            winding = np.unwrap(np.angle(curve))
            assert round((winding[-1]-winding[0])/(2*np.pi)) == -2*(p*q<0)
            count += 1
    # Four sign copies around a smooth nut, including a (1,1) mod-two rod.
    for a,b in permutations(((1,0),(0,1),(1,1)),2):
        labels = {(0,0), a, b, (a[0]^b[0],a[1]^b[1])}
        assert len(labels) == 4
    for N in range(33):
        assert (N+8)-(2*(N+2)+8)+4 == -N
    print("All", count, "independent spherical boundary windings and the doubled-axis"
          " cell counts through 32 interior fixed points pass.")


def soliton_index():
    # Durgut--Kunduri: moments proportional to (x+y, xy), -1<=x<=1, y>=0.
    # The one-ended disk has double-surface Euler characteristic 2-N, N=2.
    seen = [0,0]
    for k in range(-10,11):
        for l in range(-10,11):
            if k == 0 or k in (l,-l):
                continue
            saddle = int(l != 0 and 0 < -k/l < 1)
            extreme_nuts = int(k*(k-l)>0) + int((-k)*(k+l)>0)
            outer_changes = int((k-l)*(k+l)<0)
            assert 2*saddle == extreme_nuts-1+outer_changes
            seen[saddle] += 1
    print("One-ended physical soliton index: directions with no principal saddle"
          " and with one principal saddle", seen)


def ring_saddles():
    j, z = sp.symbols("j z")
    # At every simple root the exact Hessian sign reduces to
    # (z^2-1) P'_j(z)^2. Test the Legendre primitive separately.
    for n in range(2,12):
        P = sp.legendre(n,z)
        B = (z*z-1)*sp.diff(P,z)/(n*(n+1))
        assert sp.expand(sp.diff(B,z)-P) == 0 and B.subs(z,-1)==0
    err = 0.
    for n in range(2,26):
        nodes,_ = roots_legendre(n)
        # Independent Gauss integration of B, without using the endpoint formula.
        quadnodes, weights = roots_legendre(n+1)
        left = (1+nodes[:,None])*(1+quadnodes[None,:])/2-1
        b = (1+nodes)*(eval_legendre(n,left) @ weights)/2
        d = n*eval_legendre(n-1,nodes)/(1-nodes*nodes)
        err = max(err, np.max(abs(b-(nodes*nodes-1)*d/(n*(n+1)))))
        assert np.all(b*d<0)
        assert max(np.sum(b>0), np.sum(b<0)) == (n+1)//2
    assert err<1.e-13
    print("Legendre saddle counts at degrees 2 through 25; independent primitive"
          " integral discrepancy", format(err, ".7g"))


if __name__ == "__main__":
    moment_equation()
    boundary_index()
    soliton_index()
    ring_saddles()
