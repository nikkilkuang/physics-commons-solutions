"""Independent check of the certificates: the ORIGINAL first-order system (k1,k2,k3,Y,f1,f2,e1,e2,u,w,Z as functions of s, constraints not used) is integrated with scipy (DOP853, double precision) or
mpmath from the axis with the centre values (Y_c,f_c,u_c) of a certificate; printed: boundary conditions u(oo), Z(oo)-1, amplitude, the constraints H,M,G along the way and the largest Kretschmann scalar."""
import sys, json
from fractions import Fraction as Fr
import numpy as np
from scipy.integrate import solve_ivp
def rhs(s, v, q):
    k1, k2, k3, Y, f1, f2, e1, e2, u, w, lZ, lb, la = v; K = k1+k2+k3; ff = f1*f1+f2*f2; E1 = (1+q*q*u*u)*ff*Y; E2 = e1*e1+e2*e2; B = w*w*Y
    return [-K*k1-Y+3+E1+E2+B, -K*k2-Y+3+E1-E2-B, -K*k3+3-E1-E2+B, -2*k2*Y, e1-k1*f1, e2-k1*f2, -(k2+k3)*e1+Y*(q*q*u*u*f1+q*u*f2), -(k2+k3)*e2+Y*(q*q*u*u*f2-q*u*f1), w, (k2-k1-k3)*w-q*q*u*ff, 2*(k3-k2), k2, k1]
def kret(v, q):
    k1, k2, k3, Y, f1, f2, e1, e2, u, w = v[:10]; d = rhs(0, list(v), q); return 4*((d[0]+k1*k1)**2+(d[1]+k2*k2)**2+(d[2]+k3*k3)**2+(Y+k1*k2)**2+(k1*k3)**2+(k2*k3)**2)+8*Y*(k1-k2)**2
def cons(v, q):
    k1, k2, k3, Y, f1, f2, e1, e2, u, w = v[:10]; ff = f1*f1+f2*f2; E1 = (1+q*q*u*u)*ff*Y; E2 = e1*e1+e2*e2; B = w*w*Y
    return k1*k2+k1*k3+k2*k3+Y-3-E1+E2-B, k1-k2-2*((f1*e1+f2*e2)+q*u*(f1*e2-f2*e1)), q*(f1*e2-f2*e1)-w*Y
def run(q, Yc, fc, uc, s0=1e-4, S=16.):
    E1 = (1+q*q*uc*uc)*fc*fc*Yc; K1 = K2 = (3-Yc+E1)/2; K3 = (3-E1-K1-K2)/3; g1 = q*q*uc*uc*Yc*fc/2; g2 = -q*uc*Yc*fc/2; w1 = -q*q*uc*fc*fc/2     # first order in s at the axis
    v = [K1*s0, K2*s0, 1/s0+K3*s0, Yc-K2*Yc*s0**2, fc+(g1-K1*fc)*s0**2/2, g2*s0**2/2, g1*s0, g2*s0, uc+w1*s0**2/2, w1*s0, np.log(Yc*s0**2)+(K3-K2)*s0**2, 0., 0.]
    o = solve_ivp(rhs, (s0, S), v, args=(q,), method='DOP853', rtol=1e-13, atol=1e-16, dense_output=True); V = o.y; e = V[:, -1]; a = np.hypot(e[4], e[5])/np.sqrt(e[3]); h = np.array([cons(V[:, j], q) for j in range(V.shape[1])]); K = max(kret(V[:, j], q) for j in range(V.shape[1])); i = np.argmax([kret(V[:, j], q) for j in range(V.shape[1])])
    return e[8], np.exp(e[10])-1, a, np.abs(h[V[2] < 50]).max(), K, o.t[i], V[:, i]
if __name__ == "__main__":
    for fn in sys.argv[2:]:
        q = float(Fr(sys.argv[1]))
        for z in json.load(open(fn)):
            lo, hi = [float(Fr(t)) for t in z['a']]; u, Z, a, h, K, s, _ = run(q, *z['X']); print("a in [%.5f,%.5f] centre %.6f: found amplitude %.6f  u(oo)=%.1e  Z(oo)-1=%.1e  constraints %.0e  max K=%.4f at s=%.3f (certificate K<=%.1f)" % (lo, hi, (lo+hi)/2, a, u, Z, h, K, s, z['K']))
