"""Rigorous enclosure of the amplitude a(Y0) of the static Einstein-Maxwell solutions with an extremal horizon (Theorem 10, part (iii)), in ball arithmetic.
Variables R=k3/k2, T=(1-2p^2)/k2, k2, Y, p, e, g=beta e, P=beta p as functions of the proper distance s; a = lim P.
1. throat: for 0<k2<=A the solution stays in a box around the fixed point (R,T)=(l,2/(kappa0(2+l))), because the vector field points inwards on its faces.
2. from k2=A outwards: Taylor polynomials with a verified error bound (function step).
3. at every step P(s) < a <= P(s)+g(s)/k2(s), because P'=beta e(1-2p^2) lies between 0 and g, g'=-k3 g, k3>=k2 and k2 increases.
usage: python3 horizon_bound.py [Y0 ...]      (rational numbers in (0,6); a few seconds each)"""
import sys
from fractions import Fraction as Fr
import numpy as np
from flint import arb, arb_mat, fmpq
from cap_tm import *
from cap_cand import solve_step, LD, CLD
NV = 8
def field(y, v, q=None):
    """- d/ds of (R,T,k2,Y,p,e,g,P)   (the integration variable is y=-s)"""
    R, T, k, Y, p, e, g, P = v; k1 = k+2*(p*e); kT = k*T
    return (k1*(R*R-1)-Y*T+k*(R*(R-1)), k1*((R+2)*T)-kT-2, k*(k-k1*R), 2*(k*Y), k*p-e*kT, (k*e)*(R+1), (k*g)*R, -(g*kT))
def throat(Y0, A):
    """balls for the eight variables at the point k2=A of the solution that leaves the throat Y=Y0"""
    Y0 = arb(fmpq(Y0.numerator, Y0.denominator)); A = arb(A); k0 = (6-Y0).sqrt(); e0 = k0/arb(2).sqrt(); a, b = arb(1), arb(1000); cub = lambda l: (l*l-1)*(l+2)-2*Y0/(k0*k0)
    for _ in range(150):                                                        # the positive root l by bisection
        m = ((a+b)/2).mid()
        if cub(m) > 0: b = m
        elif cub(m) < 0: a = m
        else: break
    l = a.union(b); T0 = 2/(k0*(2+l)); one = arb(0, 1); kb = A*arb(.5, .5); crude = arb(.75, .2500001)
    for size in (2, 8, 32, 128):
        for i in range(1, 60):
            r1 = size*A*(1+l*l)/k0; r2 = r1*T0*arb(i)/10; Rb, Tb = l+r1*one, T0+r2*one
            if not (Tb > 0 and Rb > 1): continue
            # inside the box, as long as e/e0 is in [.5,1]:  p^2=(1-k2 T)/2,  d ln Y/d k2=-2/(k1 R-k2),  d ln e/d k2=-(1+R)/(k1 R-k2);  this gives a smaller range of e, so e/e0 never leaves [.5,1]
            pb = ((1-kb*Tb)/2).sqrt(); eb = e0*crude; den = (kb+2*pb*eb)*Rb-kb
            if not den > 0: continue
            en = e0*(-((1+Rb)*kb/den)).exp()
            if not en > e0*arb(.51): continue
            den = (kb+2*pb*en)*Rb-kb; eb = e0*(-((1+Rb)*kb/den)).exp(); Yb = Y0*(-(2*kb/den)).exp(); f = lambda R, T: [-x for x in field(None, (R, T, kb, Yb, pb, eb, arb(0), arb(0)))[:2]]
            if f(l+r1, Tb)[0] < 0 and f(l-r1, Tb)[0] > 0 and f(Rb, T0+r2)[1] < 0 and f(Rb, T0-r2)[1] > 0: beta = 1/Yb.sqrt(); return [Rb, Tb, A, Yb, ((1-A*Tb)/2).sqrt(), eb, beta*eb, beta*pb]
    raise ValueError("no invariant box")
def step(v, h, e, tb, sub=2):
    """error bound after one step.  |true-v|' <= M |true-v|+|D| with M_ij>=|h dF_i/dx_j| (i!=j) and M_ii>=h dF_i/dx_i (with sign) on the tube, so |true-v| <= exp(M) e+exp(M+) |D| (comparison theorem for
    M_ij>=0, i!=j).  The same bound with the positive part M+ of M increases with s and has to stay inside the tube"""
    g = field(None, v); D = [up((dsig(v[i])+g[i]*arb(h)).sup()) for i in range(NV)]; one = [[arb(int(i == j)) for j in range(NV)] for i in range(NV)]; w = arb(h)/sub
    for m in range(sub):
        G = field(None, [Dual(rng(v[i], tb[i], m, sub), one[i]) for i in range(NV)]); M = [up(G[i].g[k]) if i != k else (-G[i].g[i]).upper() for i in range(NV) for k in range(NV)]
        E = arb_mat(NV, NV, [x*w for x in M]).exp(); Ep = arb_mat(NV, NV, [x.max(Z0)*w for x in M]).exp(); s = [up(sum((Ep[i, k]*(e[k]+D[k]/sub) for k in range(NV)), Z0)) for i in range(NV)]
        if not all(a < b for a, b in zip(s, tb)): return None
        e = [up(sum((E[i, k]*e[k]+Ep[i, k]*D[k]/sub for k in range(NV)), Z0)) for i in range(NV)]
    return e
def enclosure(Y0, A=2.0**-44, N=24, verbose=False):
    set_degrees(N, 0, N, 0); v = throat(Fr(Y0), A); x = [float(z.mid()) for z in v]; e = [up(z-arb(y)) for z, y in zip(v, x)]; vb = [TM([fmpz_poly([toint(z)]), None, None, None]) for z in x]; x = np.array(x, LD); s = 0.; h = 1/16; n = 0; lo = hi = None
    while s < 400:
        c = solve_step(field, np.array(x, CLD)[:, None, None]*np.array([1, 0, 0, 0])[None, :, None], LD(-s), LD(h), None, N)[:, :, 0, 0].real; P = [cand([c[i][:, None], None, None, None]) for i in range(NV)]
        d = [up(e[i]+(at0(P[i])-vb[i]).sup()) for i in range(NV)]; m = sum(d, Z0); new = None
        for f in (1, 4, 16, 64):                                                # size of the tube around the candidate
            if new is None: new = step(P, h, d, [up(d[i]*2+f*m*arb(.02)) for i in range(NV)])
        if new is None:
            h /= 2; assert h > 1e-4, "tube left at s=%.3f" % s; continue
        e = new; vb = [at1(z) for z in P]; x = c.sum(1); s += h; n += 1; h = min(1/16, 2*h) if n % 8 == 0 else h; w = [ball(TM(z.c, y)) for z, y in zip(vb, e)]; k, g, P_ = w[2], w[6], w[7]
        if verbose and n % 32 == 0: print("   s=%.2f k2=%.3e errors " % (s, float(k.mid())), " ".join("%.0e" % float(z) for z in e))
        if k > 0: a, b = P_.lower(), (P_+g/k).upper(); lo = a if lo is None or a > lo else lo; hi = b if hi is None or b < hi else hi
        if float(w[0].mid())-1 < 1e-6 and float((g/k).mid()) < 1e-7: return lo, hi, s, n, w
    raise ValueError("outer region not reached")
if __name__ == "__main__":
    print("    Y0      a(Y0): proved enclosure           length of the integration (steps)   k2, k3/k2 at the end")
    for y in sys.argv[1:] or ['5.99', '5.9', '5.5', '5', '4', '3.68', '3', '2', '1', '0.5', '0.1', '0.01']:
        lo, hi, s, n, w = enclosure(y); print("%7s   %.7f < a < %.7f   %8.2f (%d)   %.7f %.7f" % (y, float(lo)-5e-8, float(hi)+5e-8, s, n, float(w[2].mid()), float(w[0].mid())), flush=True)
