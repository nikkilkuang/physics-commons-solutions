"""The literal statement of A3 ("d Zbar != 0 on the interface r = R") is false on a general orbit surface (numerical evidence).

Surface: genus 1, Sigma = {r = 0.3}, core in r < R_0 = 1 (a tube between two slits on r = 0.985), R = 4.1 > 4 R_0, q flat for r > 1.
Part A (fast): qbar on 1 < r < R is the constant anisotropic structure with A = diag(C, 1/C) in (log r, theta).  It is smooth up to
   r = R, elliptic, and equal to q outside: a structure as in A0.  The critical point reaches r = R at a finite C.
Part B: qbar = q + N^2 df^2 with N = 1 and
       f = T xi(r) [1 - eta(r)(1 - cos 2m theta)/2],  m = 320,
   f = T on Sigma and for r <= 1, 0 <= f <= T, f = 0 on r = R, smooth on the closed ball, even at the axis, d_r f != 0 on r = R.
   These are the conditions of [A 2.3].  T = 0 gives no critical point in r >= R, T = 0.5 gives one in r > R; by continuity
   a critical point lies on r = R for some T in between.
Run: python3 cross_interface.py A          (75 s, 2 processes)
     python3 cross_interface.py B [nodes per period of cos(2m theta), default 12]     (90 s, 4 processes with 4 threads)
"""
import sys, time, numpy as np
from concurrent.futures import ProcessPoolExecutor
from orbit_fem import Orbit
R, r0, rs = 4.1, 0.3, .985
def step(t):                                # smooth step 0 -> 1
    t = np.clip(t, 0, 1); a = np.zeros_like(t); b = np.zeros_like(t); i = t > 0; j = t < 1
    a[i] = np.exp(-1/t[i]); b[j] = np.exp(-1/(1-t[j])); return a/(a+b)
def step1(t):                               # flat at t = 0; value 1 and slope 1 at t = 1
    t = np.clip(t, 0, 1); a = np.zeros_like(t); i = t > 0; a[i] = np.exp(1-1/t[i]); return a
def grid(Nt, r2, w, k=1, ta=.08, L=.6, tc=1.40):
    seg = [(np.log(r0), np.log(.9), 20*k), (np.log(.9), np.log(rs), 8*k), (np.log(rs), 0., 3*k), (0., np.log(1+w), 12*k),
           (np.log(1+w), np.log(r2), 24*k), (np.log(r2), np.log(R), 20*k)]
    x = np.concatenate([np.linspace(a, b, n+1)[:-1] for a, b, n in seg]+[[np.log(R)]])
    ks = 28*k; n = int(round(L/np.pi*Nt)); a1 = int(round(ta/np.pi*Nt)); a2 = int(round((tc-L/2)/np.pi*Nt))
    return Orbit(r0, R, len(x)-1, Nt, handles=[(ks, a1, ks, a2, n, 'tube')], x=x)
def outermost(o, nmax=80):
    best = None
    for th in np.linspace(.05, 3.1, 60):
        W, res = o.newton(1.03*np.exp(1j*(np.pi/2-th)), nmax)
        if res < 1e-9 and W.real > 0 and abs(W) > .99 and (best is None or abs(W) > abs(best)): best = W
    return best
def report(o):
    nz, mn = o.zeros_outside(80); W = outermost(o) if nz else None
    return nz//2, mn, None if W is None else (abs(W), np.pi/2-np.angle(W)), o.u.max()/(np.pi*R), o.u[o.nid][-1].max()/(np.pi*R)
def ideal(o, C):
    A = np.zeros((o.Nx, o.Nt, 3)); A[..., 0] = A[..., 1] = 1; s = o.xc > 0; A[s, 0] = C; A[s, 1] = 1/C; o.solve(A); return report(o)
def partA(k):
    o = grid(400*k, .97*R, .03, k); out = []
    for C in (1, 5, 10, 15, 25, 50, 200): out.append((C,)+ideal(o, C))
    a, b = 10., 50.
    for _ in range(16):
        c = np.sqrt(a*b)
        if ideal(o, c)[0]: b = c
        else: a = c
    return k, o.ndof, out, a, b, ideal(o, b)
def partB(p):
    T, ppp, m, r2, w = p; t = time.time(); o = grid(m*ppp, r2, w); r = np.exp(o.x)[:, None]
    f = (1-step1((r-r2)/(R-r2)))*(1-step((r-1)/w)*(1-np.cos(2*m*o.t)[None, :])/2)
    o.solve(o.A_from_f(f, T)); return (T, f.min(), f.max(), np.abs(f[-1]).max(), o.ndof)+report(o)+(time.time()-t,)
if __name__ == '__main__':
    if sys.argv[1] == 'A':
        with ProcessPoolExecutor(2) as ex:
            for k, nd, out, a, b, last in ex.map(partA, (1, 2)):
                print(f"Part A, grid level {k} ({nd} unknowns)")
                for q in out: print(f"  C = {q[0]:4d}: critical points in r > R: {q[1]};  min |dZbar/dZ| on r=R {q[2]:.4f};  max rho_bar/(pi R) {q[4]:.4f}" + (f";  r/R = {q[3][0]:.4f}, theta = {q[3][1]:.3f}" if q[3] else ""))
                print(f"  crossing at C* in [{a:.5f}, {b:.5f}]:  r/R = {last[2][0]:.6f}, theta = {last[2][1]:.4f}, min |dZbar/dZ| on r=R = {last[1]:.1e}")
    else:
        ppp = int(sys.argv[2]) if len(sys.argv) > 2 else 12
        Ts = (0., .2, .35, .5) if ppp == 12 else (.5,)
        print(f"Part B, m = 320, {ppp} nodes per period of cos(2 m theta)")
        with ProcessPoolExecutor(4) as ex:
            for q in ex.map(partB, [(T, ppp, 320, .97*R, .03) for T in Ts]):
                print(f"  T = {q[0]:.2f}: f/T in [{q[1]:.3f}, {q[2]:.3f}], max |f|/T on r=R {q[3]:.0e}, {q[4]} unknowns;  critical points in r > R: {q[5]};  min |dZbar/dZ| on r=R {q[6]:.4f};  max rho_bar/(pi R) on B_R {q[8]:.4f}, on r=R {q[9]:.4f}" + (f";  r/R = {q[7][0]:.4f}, theta = {q[7][1]:.3f}" if q[7] else "")+f"  ({q[10]:.0f} s)", flush=True)
