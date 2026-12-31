"""Thin-shell code for the spherically symmetric Einstein-Vlasov system around a black hole.  Written by the referee of review 10 (reviews/review10_complete.md)
without using evolve.py; the functions below are copied without change from that referee's file nshell.py.  Used by cross_check_shells.py.
Referee's description: infinitesimally thin shells, piecewise Schwarzschild in between.
Between crossings each shell is a geodesic in the mean mass (own local energy eps constant); at a crossing the pair exchanges
energy and momentum q such that W_A eps_A+W_B eps_B and W_A q_A+W_B q_B are conserved (this is the pair form (3.5),(3.6)).
Time t is normalised at infinity through e^{mu+lam}. M=1."""
import numpy as np
from numba import njit

@njit(cache=True)
def en(r, q, L, m):
    x = 1-2*m/r
    if x <= 0: return -1.0
    return np.sqrt(x*(1+L/r**2+x*q*q))

@njit(cache=True)
def esolve(r, q, L, mi, W):              # eps = e(r,q,L; mi+W eps/2)
    e = en(r, q, L, mi)
    for _ in range(6): e = en(r, q, L, mi+.5*W*e)
    return e

@njit(cache=True)
def rhs(r, q, L, m, s):
    x = 1-2*m/r; n2 = 1+L/r**2; e = np.sqrt(x*(n2+x*q*q))
    return s*x*x*q/e, s*(-(m/r**2)*(n2+2*x*q*q)+x*L/r**3)/e

@njit(cache=True)
def step(r, q, L, W, ep, order, Mp, dt, rfreeze):
    """one RK4 step for all shells; masses from ep (constant between crossings)"""
    n = len(r); mi = Mp
    mb = np.empty(n)
    for k in range(n):
        i = order[k]; mb[i] = mi+.5*W[i]*ep[i]; mi += W[i]*ep[i]
    s = 0.0; sg = np.empty(n)
    for k in range(n-1, -1, -1):
        i = order[k]; x = 1-2*mb[i]/r[i]; v2 = 1+L[i]/r[i]**2+x*q[i]**2; u2 = x*q[i]**2/v2
        d = W[i]*ep[i]*(1+u2)/(r[i]*x); sg[i] = np.exp(-(s+.5*d)); s += d
    for i in range(n):
        if r[i]-2*mb[i] < rfreeze and q[i] < 0: continue
        h = dt; m = mb[i]
        # substeps close to the horizon
        ns = 1+int(min(200., abs(dt)*(.6/max(r[i]-2*m, 1e-9))))
        if r[i] > 6: ns = 1
        h = dt/ns; a, b = r[i], q[i]
        for _ in range(ns):
            k1 = rhs(a, b, L[i], m, sg[i]); k2 = rhs(a+.5*h*k1[0], b+.5*h*k1[1], L[i], m, sg[i])
            k3 = rhs(a+.5*h*k2[0], b+.5*h*k2[1], L[i], m, sg[i]); k4 = rhs(a+h*k3[0], b+h*k3[1], L[i], m, sg[i])
            a += h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); b += h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
        r[i], q[i] = a, b
        # project q on eps = const (keeps the sign of q)
        x = 1-2*m/a; z = (ep[i]**2/x-(1+L[i]/a**2))/x
        if z > 1e-6*b*b and z > 1e-8: q[i] = np.sign(b)*np.sqrt(z)
        else: ep[i] = ep[i]                     # near a turning point: keep q from RK4

@njit(cache=True)
def cross(iA, iB, rc, r, q, L, W, ep, mi):
    """A was inside, B outside; exchange order. mi = mass inside both"""
    eA, eB, qA, qB = ep[iA], ep[iB], q[iA], q[iB]
    WA, WB = W[iA], W[iB]
    m = mi+.5*(WA*eA+WB*eB); x = 1-2*m/rc
    vA = np.sqrt(1+L[iA]/rc**2+x*qA*qA); vB = np.sqrt(1+L[iB]/rc**2+x*qB*qB); uA = np.sqrt(x)*qA/vA; uB = np.sqrt(x)*qB/vB
    dE = WA*WB*eA*eB*(1-uA*uB)/(rc*x)*(1.0 if uA > uB else -1.0)
    if WA == 0 and WB == 0: return
    if WA > 0: e2A = eA-dE/WA
    else: e2A = eA*(1-WB*eB*(1-uA*uB)/(rc*x)*(1.0 if uA > uB else -1.0))
    if WB > 0: e2B = eB+dE/WB
    else: e2B = eB*(1+WA*eA*(1-uA*uB)/(rc*x)*(1.0 if uA > uB else -1.0))
    dq = -(uA+uB)*(1.0 if uA > uB else -1.0)*eA*eB/(rc*x*np.sqrt(x))*(-1.0)     # sign fixed below
    # (3.6): dq_A = -(e^{2lam}/r) W_B <vA><vB> (uA+uB) sgn(uB-uA)
    sgn = 1.0 if uB > uA else -1.0
    q2A = qA-WB*vA*vB*(uA+uB)*sgn/(rc*x); q2B = qB+WA*vA*vB*(uA+uB)*sgn/(rc*x)
    ep[iA], ep[iB], q[iA], q[iB] = e2A, e2B, q2A, q2B

@njit(cache=True)
def resort(r, q, L, W, ep, order, Mp, cnt):
    n = len(r); mi = np.empty(n+1); mi[0] = Mp
    for k in range(n): mi[k+1] = mi[k]+W[order[k]]*ep[order[k]]
    for k in range(1, n):
        j = k
        while j > 0 and r[order[j-1]] > r[order[j]]:
            A, B = order[j-1], order[j]
            cross(A, B, .5*(r[A]+r[B]), r, q, L, W, ep, mi[j-1])
            order[j-1], order[j] = B, A; mi[j] = mi[j-1]+W[B]*ep[B]; cnt[0] += 1
            j -= 1
