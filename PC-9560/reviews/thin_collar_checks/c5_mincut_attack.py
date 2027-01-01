"""c5: attack on Prop. 4.6 by computed hulls.  S = unit sphere, collar 0 <= d < h0 flat (H_d = 2/(1+d) <= 2).  Outside the collar the metric is as wild as possible:
over a set G of angles theta it is so expensive that the hull can never enter (U is forced there), over the complement it is so cheap that the hull enters for free (area 0).
G is a random union of rings/discs (tentacles, gaps, pieces of the hull that reach the collar from outside).  In the collar the least area is computed (exactly for the discrete
functional) by max-flow/min-cut: rotationally symmetric sets, cut metric with 28 edge directions (56 neighbours) in the conformal coordinates (theta, l = log(1+d)), area density 2 pi e^(2l) sin(theta).
Question: how small can A_0/h_0 be if the hull touches S?  Theory for one disc, first contact: T = tangent plane, A_0/h_0 = pi (2+h_0).
A counterexample to Prop. 4.6 would show up as contact with A_0/h_0 -> 0.     usage: c5_mincut_attack.py [h0 [seconds]]"""
import numpy as np, sys, time
from math import gcd
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow, breadth_first_order
rng = np.random.default_rng(3); Q = 3
OFF = [(a, b) for a in range(0, 7) for b in range(-Q, Q+1) if gcd(a, abs(b)) == 1 and (a > 0 or b == 1)]
ang = np.array([np.arctan2(b, a) % np.pi for a, b in OFF]); o = np.argsort(ang); srt = ang[o]; nd = len(OFF); gap = np.empty(nd)
for i in range(nd): gap[o[i]] = ((srt[(i+1) % nd]-srt[i-1]) % np.pi)/2
def cutlen(phi):                                                     # length of a unit segment of direction phi in the cut metric (should be 1)
    return sum(g/2*abs(np.sin(phi-a)) for g, a in zip(gap, ang))
print('directions', nd, ' cut metric error for slopes 0..1: %.4f .. %.4f' % (min(cutlen(p)-1 for p in np.linspace(0, .8, 200)), max(cutlen(p)-1 for p in np.linspace(0, .8, 200))))
def hull(h0, nl, tmax, G):
    L = np.log(1+h0); e = L/nl; nt = int(tmax/e); th = (np.arange(nt)+.5)*e; N = nl+2*Q                                # rows 0..Q-1: E_0 (below S); Q..Q+nl-1 collar; then outside
    idx = lambda i, k: i*N+k; I, K = np.meshgrid(np.arange(nt), np.arange(N), indexing='ij'); r, c, w = [], [], []; col = (K >= Q) & (K < Q+nl)
    for (a, b), g in zip(OFF, gap):
        m = (I+a < nt) & (K+b >= 0) & (K+b < N); i, k = I[m], K[m]; q = ((k >= Q) & (k < Q+nl)) | ((k+b >= Q) & (k+b < Q+nl)); i, k = i[q], k[q]
        tm = (i+.5+a/2)*e; lm = np.clip((k-Q+.5+b/2)*e, 0, L); f = 2*np.pi*np.exp(2*lm)*np.sin(tm)*g/2*e/np.hypot(a, b)
        r += [idx(i, k), idx(i+a, k+b)]; c += [idx(i+a, k+b), idx(i, k)]; w += [f, f]
    s, t = nt*N, nt*N+1; inG = G(th); big = 1e3
    low = (K < Q).ravel(); topE = ((K >= Q+nl) & ~inG[I]).ravel(); topU = ((K >= Q+nl) & inG[I]).ravel(); al = np.arange(nt*N)
    r += [np.full(low.sum(), s), np.full(topE.sum(), s), al[topU]]; c += [al[low], al[topE], np.full(topU.sum(), t)]; w += [np.full(low.sum()+topE.sum(), big), np.full(topU.sum(), big)]
    r, c, w = map(np.concatenate, (r, c, w)); sc = 5e5; A = csr_matrix((np.round(w*sc).clip(0, 2**30).astype(np.int32), (r, c)), shape=(nt*N+2,)*2)
    R = maximum_flow(A, s, t); res = A-R.flow; res.eliminate_zeros(); E = np.zeros(nt*N+2, bool); E[breadth_first_order(res > 0, s, return_predecessors=False)] = True
    return R.flow_value/sc, ~E[:nt*N].reshape(nt, N)[:, Q:Q+nl], th, e
h0 = float(sys.argv[1]) if len(sys.argv) > 1 else 0.3; T = float(sys.argv[2]) if len(sys.argv) > 2 else 45.
t0 = time.time(); nl = 24; tc = np.arccos(1/(1+h0)); lo, hi = 0.6*tc, 1.6*tc
for _ in range(7):
    mid = (lo+hi)/2; a, U, th, e = hull(h0, nl, 2.0*tc, lambda x: x < mid)
    if U[:, 0].any(): hi, ah = mid, a
    else: lo = mid
print(f'h0 = {h0}: one disc: first contact at theta_1 = {hi:.4f} (theory {tc:.4f}), A_0/h_0 = {ah/h0:.3f} (theory {np.pi*(2+h0):.3f}),  t = {time.time()-t0:.1f}s', flush=True)
m = np.inf; cnt = ncon = 0; mind = np.inf
while time.time()-t0 < T:
    k = rng.integers(1, 6); ed = np.sort(rng.uniform(0, 1.8*tc, 2*k)); ed[0] = 0 if rng.random() < .6 else ed[0]
    if rng.random() < .5: ed[1::2] = np.maximum(ed[1::2], np.append(ed[2::2], 1.7*tc)-rng.uniform(0, .15)*tc)           # windows with thin tentacles of the hull between them
    a, U, th, e = hull(h0, nl, 2.0*tc, lambda x: (np.searchsorted(ed, x) % 2 == 1)); cnt += 1
    if U[:, 0].any(): ncon += 1; m = min(m, a/h0)
print(f'   {cnt} random windows (1-5 rings, half of them with thin tentacles), {ncon} with contact, smallest A_0/h_0 with contact = {m:.3f};  t = {time.time()-t0:.1f}s', flush=True)
