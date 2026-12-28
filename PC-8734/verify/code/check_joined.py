"""Theorem 3 with smooth joints, and Remark (iv) of Section 2.4: Renyi entropies of the radiation of a hole that is made of two joined intervals, for free fermions (c = 1).

Two open chains of L/2 sites start in the state exp(-(beta/4-1/2)H)|dimers>.  The joints are switched on smoothly during the time tau (a sudden joint also excites
slow modes at the band edge, which do not exist in the continuum).
  line:   Theorem 3.  half-line | chain | chain | half-line; the three joints are switched on together, centred at time 0.  Each half-line (L + 40 sites) starts in its ground state.
          S_n(R_t) is compared with  (1+1/n)/6 * [log g(l) + log t] + C_n,  l = min(t, L-t),  with ONE constant C_n for all times.
  tw > 0: Remark (iv).  The chains are joined at both ends (points p and q) at time 0 and form a closed ring until the time tw >= tau, which is then opened crosswise at q
          to an infinite line in its ground state.  S_n(R_t) is compared with  (1+1/n)/6 * [log u(l) + log t] + const_n,  u(l) = sinh(pi l/beta) beta/pi,
          l = t before and l = L - t - 2 tw after the Page time (free fermions have the smallest entropy that the theorem allows), one constant on each side.
On the lattice the velocity falls with the energy, so the ring has a little more thermal entropy than S_0 = 2 s L.  `excess` computes the difference; it appears in S_n(R_t) after the Page time.
"corrected" is the comparison of Theorem 3 with one constant for all times when it is subtracted there.  Nothing is fitted in it.
g(x) = sinh(kx)/(k cosh(kx)^(1/2)), k = 2 pi/beta, is the solution of Hill's equation that starts at the end of an interval.  log t is replaced by the exact expression for a bath of finite length.

Usage: python3 check_joined.py L beta tau {line|tw}      writes ../data/joined_L<L>_b<beta>_tau<tau>_{line|tw<tw>}.json
"""
import json, math, sys, time
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigvalsh, qr

def renyi(X):
    q = np.clip(eigvalsh(X @ X.conj().T), 1e-15, 1 - 1e-15)
    return [float(-(q*np.log(q) + (1 - q)*np.log1p(-q)).sum())] + [float(np.log(q**n + (1 - q)**n).sum()/(1 - n)) for n in (2, 3)]
chain = lambda n: eigh_tridiagonal(np.zeros(n), -0.5*np.ones(n - 1))

def switch(C, U, bonds, tau, m):
    """evolve C during tau while the hopping -g(t)/2 on the given bonds grows smoothly from 0 to its full size; U(dt) evolves with all other terms"""
    dt = tau/m; half, full = U(dt/2), U(dt); C = half@C
    for j in range(m):
        x = (j + .5)/m; a = 0.5*dt*(x - math.sin(2*math.pi*x)/(2*math.pi))
        for i, k, sign in bonds: ri, rk = C[i].copy(), C[k].copy(); C[i] = math.cos(a)*ri + 1j*sign*math.sin(a)*rk; C[k] = math.cos(a)*rk + 1j*sign*math.sin(a)*ri
        C = (full if j < m - 1 else half)@C
    return C

def pieces(L, beta):
    h = L//2; e2, Q2 = chain(h); D = np.zeros((h, h//2)); D[np.arange(0, h, 2), np.arange(h//2)] = D[np.arange(1, h, 2), np.arange(h//2)] = 2**-.5
    piece = qr(Q2@(np.exp(-(beta/4 - .5)*(e2 - e2[0]))[:, None]*(Q2.T@D)), mode='economic')[0]; psi = np.zeros((L, h), complex); psi[:h, :h//2] = piece; psi[h:, h//2:] = piece
    return h, e2, Q2, psi
FR = (.05, .1, .15, .2, .25, .3, .35, .4, .45, .55, .6, .65, .7, .75, .8, .85, .9, .95)

def excess(L, beta):
    a = np.abs(beta*np.cos((np.arange(400000) + .5)*math.pi/400000)); u = np.logaddexp(0, a); f = np.exp(-u); h = [f*u - (1 - f)*np.log1p(-f)] + [np.log(f**n + (1 - f)**n)/(1 - n) for n in (2, 3)]
    return np.array([L*x.mean() - (1 + 1/n)*math.pi*L/(6*beta) for n, x in zip((1, 2, 3), h)])

def line(L, beta, tau):
    h, e2, Q2, psi = pieces(L, beta); k = 2*math.pi/beta; o = L + 40; N = L + 2*o; hole = np.arange(L) + o; v = chain(o)[1][:, :o//2]
    C = np.zeros((N, h + o), complex); C[o:o + L, :h] = psi; C[:o, h:h + o//2] = v; C[o + L:, h + o//2:] = v
    joints = [o - 1, o + h - 1, o + L - 1]; off = -0.5*np.ones(N - 1); off[joints] = 0; ec, Qc = eigh_tridiagonal(np.zeros(N), off)
    if tau: C = (Qc*np.exp(.5j*ec*tau))@(Qc.T@C); C = switch(C, lambda d: (Qc*np.exp(-1j*ec*d))@Qc.T, [(j, j + 1, 1) for j in joints], tau, max(20, round(tau)))      # start at -tau/2
    e, Q = chain(N); coef = Q.T@C; rows = []; at = lambda t: renyi((Q[hole]*np.exp(-1j*e*(t - tau/2)))@coef)
    for t in (f*L for f in FR if f*L >= max(tau/2, beta/2)):
        l = min(t, L - t); S = at(t); f = (math.log(math.sinh(k*l)/(k*math.sqrt(math.cosh(k*l)))) + math.log(2*o/math.pi*math.sin(math.pi*t/(2*o))))/6
        rows.append([t, *S, *(S[n - 1] - (1 + 1/n)*f for n in (1, 2, 3)), int(t > L/2)])
    return rows, at(L/2)

def ring(L, beta, tau, tw):
    h, e2, Q2, psi = pieces(L, beta); Nb = 2*(L + 20); N = L + Nb; o = Nb//2; hole = np.arange(L) + o; bath = np.r_[np.arange(o), np.arange(o) + o + L]
    wall = np.concatenate([e2, e2]); W = np.zeros((L, L)); W[:h, :h] = W[h:, h:] = Q2; sign = 1 if h % 2 else -1             # sign of the closing bond: closed shell
    psi = switch(psi, lambda d: (W*np.exp(-1j*wall*d))@W.T, [(h - 1, h, 1), (L - 1, 0, sign)], tau, max(10, round(2*tau)))
    R = np.diag(np.full(L - 1, -0.5), 1); R[0, -1] = -0.5*sign; er, Qr = np.linalg.eigh(R + R.T); psi = (Qr*np.exp(-1j*er*(tw - tau)))@(Qr.T@psi)
    C = np.zeros((N, h + o), complex); C[o:o + L, :h] = psi; C[bath, h:] = chain(Nb)[1][:, :o]; e, Q = chain(N); coef = Q.T@C; rows = []; at = lambda t: renyi((Q[hole]*np.exp(-1j*e*t))@coef)
    for t in (f*L for f in FR):
        l = t if t < L/2 - tw else L - t - 2*tw
        if l < beta: continue
        S = at(t); f = (math.log(math.sinh(math.pi*l/beta)*beta/math.pi) + math.log(t))/6
        rows.append([t, *S, *(S[n - 1] - (1 + 1/n)*f for n in (1, 2, 3)), int(t > L/2)])
    return rows, at(L/2)

if __name__ == '__main__':
    t0 = time.time(); L, beta, tau = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]); part = sys.argv[4]; tw = 0. if part == 'line' else float(part)
    rows, page = line(L, beta, tau) if part == 'line' else ring(L, beta, tau, tw); r = np.array(rows); out = dict(L=L, beta=beta, tau=tau, tw=tw, part='a' if part == 'line' else 'b', S0_half=math.pi*L/(6*beta), rows=rows, page=page)
    ex = excess(L, beta); out['excess'] = ex.tolist()
    for name, w in (('all', r[:, 7] >= 0), ('corrected', r[:, 7] >= 0), ('before', r[:, 7] == 0), ('after', r[:, 7] == 1)):
        d = r[w][:, 4:7] - (r[w][:, 7:]*ex if name == 'corrected' else 0); c = (d.max(axis=0) + d.min(axis=0))/2 if name in ('all', 'corrected') else np.median(d, axis=0); out[name] = dict(constants=c.tolist(), deviation=abs(d - c).max(axis=0).tolist())
    if part != 'line':                                                                                # after the Page time: distance from the replica value, which has l = L - t instead of L - t - 2 tw
        u = lambda l: np.log(np.sinh(math.pi*l/beta)); w = r[:, 7] == 1; t = r[w, 0]; f = np.array([(1 + 1/n)/6 for n in (1, 2, 3)])
        d = r[w][:, 4:7] - np.outer(u(L - t) - u(L - t - 2*tw), f) - np.array(out['before']['constants']); out['from the replica value'] = dict(smallest=d.max(axis=0).tolist(), largest=d.min(axis=0).tolist())
    fmt = lambda v: ', '.join(f'{x:.3f}' for x in v)
    print(f'L = {L}, beta = {beta:g}, tau = {tau:g}, {"Theorem 3" if part == "line" else f"Remark (iv), tw = {tw:g}"} (S_0/2 = {out["S0_half"]:.1f}): S_n up to {fmt(r[:, 1:4].max(axis=0))}; '
          + (f'one constant for all times {fmt(out["all"]["constants"])}, largest deviation {fmt(out["all"]["deviation"])}; with the excess of the entropy of the lattice ring, {fmt(ex)}: constant {fmt(out["corrected"]["constants"])}, largest deviation {fmt(out["corrected"]["deviation"])}; ' if part == 'line' else '')
          + f'before the Page time constants {fmt(out["before"]["constants"])}, largest deviation {fmt(out["before"]["deviation"])}; after it constants {fmt(out["after"]["constants"])}, largest deviation {fmt(out["after"]["deviation"])}; '
          + (f'after it S_n minus the replica value (with the constant from before): {fmt(out["from the replica value"]["largest"])} to {fmt(out["from the replica value"]["smallest"])}, expected loss {fmt([4*math.pi/(6*beta)*tw*(1 + 1/n)/2 for n in (1, 2, 3)])}; ' if part != 'line' else '')
          + f'S_n at t = L/2: {fmt(page)}; {time.time()-t0:.0f} s')
    json.dump(out, open(f'../data/joined_L{L}_b{beta:g}_tau{tau:g}_{"line" if part == "line" else f"tw{tw:g}"}.json', 'w'), indent=0)
