"""Lemma 4.4 and the identity (4.7), tested to first order in eta with thin shells of matter (M = 1).  Uses none of the other scripts.
A test particle with L in K falls from r = a <= s_L to r_b = 5/2 in the Schwarzschild metric.  All other matter has the total local energy eta.  When the
particle meets a thin shell of local energy eta_j at radius r, (3.5) integrated over the meeting gives the jump
    eta_j sign(u_j-u) (1-u u_j)/(r-2)    of ln eps.
To first order in eta the total change is linear in the distribution of the other matter, so the worst case over ALL distributions is a single shell on a
Schwarzschild geodesic (r_j, w_j, L_j).  One meeting: a gain is at most (1+|u|)/(r-2) <= 4; a loss needs u_j < u < 0 and is less than
(1-u^2)/(r-2) = (1+L/r^2)/(r eps^2), largest at r_b (for eps >= Psi_L(a_L), c_1 <= 1/4 it is less than 1.775).  Between two losses there is a gain, which is larger than
the first of them (it is at least (1-u^2)/(r-2) at a smaller r), so this is also the bound for the loss by any number of meetings.  Part 1 searches for the worst case
among random shells and shells that are constructed to meet the particle close to r_b with nearly the same velocity, and compares with these bounds at r_b.  Part 2
compares the jumps with (4.7), linearised in eta:
    beta = E/(r-2) - u Pi/r,   right side = rdot E/(r-2)^2 - (1-u^2)(Pi/r) B + u(F/r - Pi rdot/r^2),
E, Pi, F = local energy, momentum q and smooth force (3.6) of the shell while it is outside the particle, 0 otherwise.
usage: python3 check_transit_worst_case.py [number of processes]"""
import os, sys
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from multiprocessing import Pool
rb = 2.5
top = lambda L: 6/(1+np.sqrt(1-12/L))                                # s_L

def rhs(r, w, L):                                                    # (1.1) in the Schwarzschild metric
    v = np.sqrt(1+w*w+L/r**2); x = 1-2/r
    return x*w/v, -v/r**2 + x*L/(r**3*v)
def step(r, w, L, h):                                                # Runge-Kutta, order 4
    a1, b1 = rhs(r, w, L); a2, b2 = rhs(r+.5*h*a1, w+.5*h*b1, L); a3, b3 = rhs(r+.5*h*a2, w+.5*h*b2, L); a4, b4 = rhs(r+h*a3, w+h*b3, L)
    return np.maximum(r+h/6*(a1+2*a2+2*a3+a4), 2+1e-12), w+h/6*(b1+2*b2+2*b3+b4)
def jump(r, w, L, wj, Lj):
    u = w/np.sqrt(1+w*w+L/r**2); uj = wj/np.sqrt(1+wj*wj+Lj/r**2)
    return np.sign(uj-u)*(1-u*uj)/(r-2)

# ---- Part 1
def fall(a, w0, Lt, geo, h=.02):
    """smallest and largest value of (change of ln eps)/eta during the fall, for every shell in geo"""
    R, W = np.array([a]), np.array([w0]); r, w, L = [x.copy() for x in geo]
    tot = np.zeros_like(r); lo = tot.copy(); hi = tot.copy(); s = np.sign(r-R)
    while R[0] > rb:
        R1, W1 = step(R, W, Lt, h); r1, w1 = step(r, w, L, h); s1 = np.sign(r1-R1); c = np.flatnonzero(s1*s < 0)
        if c.size:
            th = (r[c]-R)/((r[c]-R)-(r1[c]-R1)); rc = R+th*(R1-R)
            tot[c] += np.where(rc > rb, jump(rc, W+th*(W1-W), Lt, w[c]+th*(w1[c]-w[c]), L[c]), 0.)
            lo = np.minimum(lo, tot); hi = np.maximum(hi, tot)
        s = np.where(s1 != 0, s1, s); r, w, R, W = r1, w1, R1, W1
    return lo, hi
TESTS = [(15., .001, -.001), (15., .25, -.001), (15., .25, -.3), (15., .25, -100.), (27.4, .001, -.3), (27.4, .25, -.001), (27.4, .25, -100.),
         (12.05, .25, -.001), (12.05, .001, -100.), (100., .25, -.001), (1e3, .25, -.3), (1e4, .25, -.001)]          # L, s_L - start, w at the start
def constructed(Lt, a, w0, h=.02):
    """initial data of shells that overtake the particle just outside r_b with a velocity slightly below its own"""
    out = []
    for rc in (rb+.002, rb+.005, rb+.01):
        R, W, n = np.array([a]), np.array([w0]), 0
        while True:
            R1, W1 = step(R, W, Lt, h)
            if R1[0] < rc: break
            R, W, n = R1, W1, n+1
        dt = h*((R-rc)/(R-R1))[0]; R, W = step(R, W, Lt, dt); u = (W/np.sqrt(1+W*W+Lt/R**2))[0]
        for f in (.003, .01, .03):
            for Lj in (1.5*Lt, 3*Lt, 10*Lt):
                uj = u-f*(1+u); r, w = R.copy(), np.array([uj/np.sqrt(1-uj*uj)*np.sqrt(1+Lj/R[0]**2)]); r, w = step(r, w, Lj, -dt)
                for _ in range(n): r, w = step(r, w, Lj, -h)
                out.append((r[0], w[0], Lj))
    return np.array(out).T
def search(k):
    rng = np.random.default_rng(100+k); Lt, below, w0 = TESTS[k]; a = top(Lt)-below
    N = 4000; P = 10.0**rng.uniform(-2, 4, N); al = rng.uniform(-1, 1, N); al = np.where(rng.random(N) < .3, np.sign(al), al)
    r = np.where(rng.random(N) < .5, 2+10.0**rng.uniform(-4, .6, N), rng.uniform(2, 60, N)); geo = np.c_[np.array([r, P*al, (P*np.sqrt(1-al*al)*r)**2]), constructed(Lt, a, w0)]
    lo, hi = fall(a, w0, Lt, geo)
    for _ in range(5):                                               # refinement around the 20 worst losses and the 20 largest gains
        best = geo[:, np.r_[np.argsort(lo)[:20], np.argsort(-hi)[:20]]]
        f = 10.0**rng.uniform(-4, -.5, (3, 40, 40))*rng.choice([-1, 1], (3, 40, 40)); new = best[:, :, None]*np.exp(f); new[0] = 2+(best[0][:, None]-2)*np.exp(f[0])
        geo = np.c_[best, new.reshape(3, -1)]; lo, hi = fall(a, w0, Lt, geo)
    i, j = np.argmin(lo), np.argmax(hi)
    u2 = 1-(1-2/rb)*(1+Lt/rb**2)/((1-2/a)*(1+w0*w0+Lt/a**2))         # velocity squared of the particle at r_b
    return Lt, a, w0, lo[i], geo[:, i], hi[j], geo[:, j], (1-u2)/(rb-2), (1+np.sqrt(u2))/(rb-2)

# ---- Part 2
def identity(R, W, Lt, r, w, L, h):
    x = 1-2/r; e0 = np.sqrt(x)*np.sqrt(1+w*w+L/r**2)                 # normalises the local energy of each shell to 1
    def parts(R, W, r, w):
        u = W/np.sqrt(1+W*W+Lt/R**2); v = np.sqrt(1+w*w+L/r**2); x = 1-2/r; out = (r > R)/e0
        E, q, F = np.sqrt(x)*v*out, w/np.sqrt(x)*out, (-(v+w*w/v)/(r*r*np.sqrt(x))+np.sqrt(x)*L/(r**3*v))*out
        rd = (1-2/R)*u; B = (1-2/R)*(1/(R*(R-2))-Lt/(R*(R*R+Lt)))
        return E/(R-2)-u*q/R, rd*E/(R-2)**2-(1-u*u)*q/R*B+u*(F/R-q*rd/R**2)
    lhs = np.zeros_like(R); I = lhs.copy(); b0, g0 = parts(R, W, r, w); b = b0.copy(); on = np.ones(R.size, bool); n = np.zeros(R.size, int)
    while on.any():
        R1, W1 = step(R, W, Lt, h); r1, w1 = step(r, w, L, h); on = on & (R1 > rb); b1, g1 = parts(R1, W1, r1, w1)
        c = (r1 > R1) != (r > R); th = np.where(c, (r-R)/np.where(c, (r-R)-(r1-R1), 1.), .5)
        lhs += np.where(on & c, jump(R+th*(R1-R), W+th*(W1-W), Lt, w+th*(w1-w), L), 0.); n += on & c
        I += np.where(on, h*(th*g0+(1-th)*g1), 0.); b = np.where(on, b1, b)          # the integrand jumps at a meeting
        R, W, r, w, g0 = R1, W1, r1, w1, g1
    return lhs, b-b0+I, n

if __name__ == "__main__":
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else min(12, os.cpu_count())) as p: res = p.map(search, range(len(TESTS)), chunksize=1)
    print("Part 1: (change of ln eps)/eta of a falling particle, largest values found by the search")
    print("     L      start    w_start   largest loss (bound)   shell (r, w, L)                 largest gain (bound)   shell (r, w, L)")
    for Lt, a, w0, lo, g1, hi, g2, bl, bg in res:
        print(f"{Lt:9.2f} {a:8.4f} {w0:9.3g} {lo:12.4f} ({-bl:.4f})   " + ("(%.4g, %.3g, %.3g)" % tuple(g1)).ljust(32) + f"{hi:10.4f} ({bg:.4f})   (%.4g, %.3g, %.3g)" % tuple(g2))
    print(f"largest loss {-min(q[3] for q in res):.3f} eta, largest gain {max(q[5] for q in res):.3f} eta;  bounds exceeded: {sum(-q[3] > q[7]+1e-6 or q[5] > q[8]+1e-6 for q in res)};  Lemma 4.4: at most 12 eta")
    rng = np.random.default_rng(3); K = 400
    Lt = np.array([15., 27.4, 12.05, 300.])[np.arange(K) % 4]; R = top(Lt)-.05; W = -np.array([.1, .5, 5.])[np.arange(K) % 3]
    P = 10.0**rng.uniform(-1, 2, K); al = rng.uniform(-1, 1, K); r = np.where(rng.random(K) < .5, R+rng.uniform(0, 2, K), 2+(R-2)*rng.uniform(.02, 1, K)); geo = (r, P*al, (P*np.sqrt(1-al*al)*r)**2)
    print("Part 2: identity (4.7) for %d shells" % K)
    for h in (.01, .005):
        lhs, right, n = identity(R, W, Lt, *geo, h); m = n > 0
        print(f"  step {h}: {m.sum()} shells meet the particle ({(n > 1).sum()} of them twice or more); |jumps| up to {np.abs(lhs).max():.3f};  largest |left - right| {np.abs(lhs-right).max():.1e}, median {np.median(np.abs(lhs-right)[m]):.1e}")
