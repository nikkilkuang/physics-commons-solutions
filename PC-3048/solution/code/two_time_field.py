"""Sec. 2.5(d): the equation of motion with a field eta(u) that depends on the absolute time u, for one region (no gradient).
Two-time form (2.20''):   h + [average of eta from t' to t] = m1 phi + m3 phi^3 + J[phi](t,t'),   J[phi](t,t') = phi(t,t) phi(t,t') - int_t'^t du (d/du phi(t,u)) phi(u,t') - phi(t,t')^2.
Time lattice of dyn_loops.py: phi(i,i-1) = phi0 fixed (microscopic time), J_ij = phi0 phi_ij - sum_{k=j+1}^{i-1} (phi_ik - phi_i,k-1) phi_kj - phi_ij^2.  All pairs of times are solved for, N^3/6 operations.
'frozen'  : the solution for a constant field equal to the present average h + (1/t) int_0^t eta.
'one-time': (E) with its kernel J[g] of one time and the field h + (1/t) int_0^t eta(u) du, which is NOT the right equation.

python3 two_time_field.py           all parts below, about 3 minutes with 4 processes; stored output: two_time_field.out
 1  without eta: two-time solution = one-time solution
 2  identity (2.21a) and its average 4 zeta(2) |dg/dl|
 3  response to a small field that is switched on at a late time
 4  m1 < 0: a region passes its instability, then the field is raised again
 5  m1 < 0: a region at rest on its upper branch in the walking field, <eta eta> = 4 tau' (g(|u-u'|) - g_rest) in units of m3^2"""
import os
for v in ('NUMBA_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ.setdefault(v, '1')
import sys, time, numpy as np, numba as nb
from multiprocessing import Pool
from scipy.integrate import quad
Z2 = np.pi**2/6; PH0 = 3.


@nb.njit(cache=True, fastmath=True)
def root(x, a, b, m1, m3):
    """solves a x - x^2 + m1 x + m3 x^3 = b, starting at x"""
    for _ in range(60):
        s = (a*x-x*x+m1*x+m3*x*x*x-b)/(a-2*x+m1+3*m3*x*x); x -= s
        if abs(s) < 1e-13*(1+abs(x)): break
    return x


@nb.njit(cache=True, fastmath=True)
def two_time(eta, h, m1, m3):
    """eta[i], i=1..N: field in step i; returns phi(i,j) for i>j"""
    N = len(eta)-1; P = np.zeros((N+1, N+1)); Q = np.zeros((N+1, N+1)); D = np.zeros((N+1, N+1)); S = np.cumsum(eta)
    for i in range(1, N+1):                                                                  # Q[j,i] = P[i,j], D[i,k] = phi_ik - phi_i,k-1
        P[i, i-1] = PH0; Q[i-1, i] = PH0
        for j in range(i-2, -1, -1):
            s = 0.
            for k in range(j+2, i): s += D[i, k]*Q[j, k]
            x = root(P[i, j+1], 2*PH0, h+(S[i]-S[j])/(i-j)+P[i, j+1]*PH0+s, m1, m3); P[i, j] = x; Q[j, i] = x; D[i, j+1] = P[i, j+1]-x
    return P


@nb.njit(cache=True, fastmath=True)
def one_time(hb, m1, m3):
    N = len(hb)-1; g = np.zeros(N+1); g[1] = PH0
    for m in range(2, N+1):
        s = 0.
        for k in range(2, m): s += (g[m-k]-g[m-k+1])*g[k]
        g[m] = root(g[m-1], 2*PH0, hb[m]+g[m-1]*PH0+s, m1, m3)
    return g


def const(x, m, m1, m3): return one_time(np.full(m+1, x), m1, m3)[m]


def gauss(c, N, rng):
    """two stationary Gaussian sequences with covariance c[0..N] (circulant embedding)"""
    a = np.concatenate((c[:N+1], c[N-1:0:-1])); lam = np.fft.fft(a).real; M = len(a); assert lam.min() > -2e-3*lam.max(); z = np.fft.fft(np.sqrt(np.maximum(lam, 0.)/M)*(rng.standard_normal(M)+1j*rng.standard_normal(M))); return z.real[:N+1], z.imag[:N+1]


def part2():
    v, rho = .7, 1.3; et = lambda u: np.sin(5*u)+2*u*u-.7; I = lambda u: -np.cos(5*u)/5+2*u**3/3-.7*u; av = lambda a, b: (I(b)-I(a))/(b-a)                    # phi(t,t') = -v ln(t-t') + rho av(t',t), t = 1
    d1 = lambda u: v/(1-u)+rho*(-et(u)*(1-u)+(I(1.)-I(u)))/(1-u)**2; b = lambda u: -v*np.log(u)+rho*(av(0., u)-av(0., 1.)); J = -quad(lambda u: d1(u)*b(u), 0, 1, limit=400, epsabs=1e-11)[0]
    R = -Z2*v*v+.5*rho**2*quad(lambda u: (av(u, 1.)-av(0., 1.))**2/u**2, 1e-9, 1-1e-9, limit=400)[0]; print(f'2  phi = -v ln(t-t\') + rho (average of eta), smooth eta: J from its definition {J:.7f}, (2.21a) {R:.7f}')
    rng = np.random.default_rng(1); a = .3; n = 400; x = (np.arange(n)+.5)/n                          # <H^2> for the covariance -ln|u-u'|, by averages over intervals (midpoints; diagonal cells exactly)
    C = -np.log(np.where(np.eye(n) > 0, np.exp(np.log(1/n)-1.5), abs(x[:, None]-x[None]))); w = np.where(x > a, 1/(1-a), 0.)/n-1/n; print(f'   <H^2>/(4 T |dg/dl|) at u = 0.3 t: from the covariance {w@C@w:.5f}, formula {-a*a*(np.log(a)/(1-a)+np.log(1-a)/a):.5f}')
    print('   average of the last term of (2.21a) / (T |dg/dl| rho^2):', -2*quad(lambda a: np.log(a)/(1-a)+np.log(1-a)/a, 0, 1)[0], '  4 zeta(2) =', 4*Z2)


def part3():
    N = 1600; print("3  response to a small field e switched on at the time t_s, m1=0; phi(t,0) minus its value without e, divided by e"); print('     l0    t_s     t   ln(t/t_s) | two-time   frozen   one-time')
    for m3, h, e in ((.1, -.02, .002), (.02, -.001, .0004)):
        g = one_time(np.full(N+1, h), 0., m3)
        for ts in (32, 160, 640):
            o = {}
            for s in (1, -1): eta = np.zeros(N+1); eta[ts+1:] = s*e; hb = h+np.concatenate(([0.], np.cumsum(eta[1:])/np.arange(1, N+1))); P = two_time(eta, h, 0., m3); q = one_time(hb, 0., m3); o[s] = (P[:, 0], q, hb)
            for t in (int(1.25*ts), 2*ts, 4*ts, N):
                if t <= N: print(f'  {(Z2/m3)**.5:5.2f} {ts:6d} {t:5d}   {np.log(t/ts):6.2f}   | {(o[1][0][t]-o[-1][0][t])/(2*e):8.3f} {(const(o[1][2][t], t, 0., m3)-const(o[-1][2][t], t, 0., m3))/(2*e):8.3f} {(o[1][1][t]-o[-1][1][t])/(2*e):8.3f}')


M3 = .4; R = -1.5; GS = (-R/3)**.5; FB = M3*(R*GS+GS**3); L0 = (Z2/M3)**.5


def part4():
    N = 1600; print(f'4  m1=-1.5 m3, m3={M3} (l0={L0:.2f}): instability of the upper branch at g_s={GS:.3f}, field h_s={FB/M3:.3f} m3.  Field h_s + lo until t_s, h_s + hi afterwards (in units of m3)'); print('    lo   hi   t_s     t   present average | phi(t,0)  frozen | phi(t,t_s)')
    for lo, hi, ts in ((-1., .3, 480), (-.5, .3, 160)):
        eta = np.zeros(N+1); eta[1:ts+1] = lo*M3; eta[ts+1:] = hi*M3; P = two_time(eta, FB, R*M3, M3); S = np.cumsum(eta)
        for t in (ts//4, ts//2, ts, int(1.3*ts), 2*ts, int(3.3*ts), N):
            if t <= N: print(f'  {lo:4.1f} {hi:4.1f}  {ts:4d}  {t:5d}      {S[t]/t/M3:+.3f}      | {P[t, 0]:+.3f}   {const(FB+S[t]/t, t, R*M3, M3):+.3f}  | '+(f'{P[t, ts]:+.3f}' if t > ts else ''))


def job(a):
    N, eps, tau4, seed = a; h = FB+eps*M3; g = one_time(np.full(N+1, h), R*M3, M3); x = np.roots([M3, 0, M3*R, -h]); gi = x[abs(x.imag) < 1e-9].real.max(); c = np.maximum(g-gi, 0.); c[0] = PH0+1-gi; o = []
    ms = np.unique(np.round(np.exp(np.arange(2, np.log(2*N/3)+1e-9, .5))).astype(int)); js = np.arange(0, N//3, 40)
    for e in gauss(c, N, np.random.default_rng(seed)): P = two_time(M3*tau4**.5*e, h, R*M3, M3); V = np.array([[P[j+m, j] for m in ms] for j in js]); low = V < GS-.35; o.append((V.mean(0), low.mean(0), np.maximum.accumulate(low, axis=1).mean(0)))
    return ms, np.array(o), g, gi


def part5(N=2400, ns=18):
    print(f"5  the same region at rest: field h_s + eps m3, eps > 0, with the walking field of variance 4 tau' per unit of g (units m3); {2*ns} samples, N={N}.  passed: share of the pairs with phi(t,t') < g_s - 0.35;  ever: share that had passed at some shorter time")
    with Pool(int(os.environ.get('NPROC', 4))) as p:
        for eps, t4 in ((.1, .1), (.1, .2), (.05, .05), (.05, .1)):
            Q = p.map(job, [(N, eps, t4, s) for s in range(ns)], chunksize=1); ms = Q[0][0]; O = np.concatenate([q[1] for q in Q]).mean(0); f = lambda x, k: ' '.join(f'{y:6.{k}f}' for y in x)
            print(f"  eps={eps}, 4 tau'={t4}:  ln(t-t')/l0 {f(np.log(ms)/L0, 2)}\n     without walk (rest at {Q[0][3]:.3f}) {f(Q[0][2][ms], 3)}\n     average of phi                 {f(O[0], 3)}\n     passed                         {f(O[1], 3)}\n     ever                           {f(O[2], 3)}", flush=True)


if __name__ == '__main__':
    N = 300; g = one_time(np.full(N+1, -.05), 0., .4); P = two_time(np.zeros(N+1), -.05, 0., .4); print('1  eta = 0: largest difference between the two-time and the one-time solution', abs(P[N, :N]-g[N:0:-1]).max())
    part2(); part3(); part4(); part5()
