# Written by a separate audit agent (Claude, same model family as the review and preparing agents; not the solver). A numerical test of (R3), not part of the proof. Unchanged apart from this line and the sys.path line (the audit's absolute path replaced by this directory).
"""Independent numerical test of (R3): sup |K| / (B w(y) w(y')) over the computed core, with
B = 1 + l + alpha, T = B^2, a0 = log(|d|/T), b0 = log(T/alpha), w = 1 + min(|y|, y-a0, b0-y).
Families: near-synchronous superradiant (d<0), just above synchrony (d>0), near-zero
superradiant frequency, mid-band, and exact ordinary trapping.  Own angular + radial code."""
import sys, json, time, numpy as np
from multiprocessing import Pool
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from angular import eigs
from radial import Green

CSTEP = float(sys.argv[3]) if (__name__ == '__main__' and len(sys.argv) > 3) else 0.035

def lam_of(m, s, al, n):
    return float(eigs(m, s, al, n + 1, N=int(n + 80 + 2.5*abs(al)))[n])

def trap_alpha(m, s, n):
    f = lambda a: (2*a + 2*np.sqrt(a*(2*a - m)))**2 - lam_of(m, s, a, n)
    lo = m/2.0 + 1e-9 if m > 0 else 1e-6
    if f(lo) >= 0:
        return None
    hi = max(2*lo, 1.0)
    while f(hi) < 0:
        hi *= 2
    for _ in range(60):
        mid = 0.5*(lo + hi)
        if f(mid) < 0: lo = mid
        else: hi = mid
    return 0.5*(lo + hi)

def one(case):
    s, m, al, d, n, fam = case
    t0 = time.time()
    try:
        lam = lam_of(m, s, al, n)
        l = max(abs(m), 1) + n
        B = 1.0 + l + al
        T = B*B
        a0, b0 = np.log(abs(d)/T), np.log(T/al)
        ydel = [np.log(1e-1), np.log(1e-2), np.log(1e-3), 0.0, 2.0]
        base = max(8*np.sqrt(max(lam, 1.0)), 8*abs(m), 64.0)
        kL = min(max(base, 2*abs(d)/1e-3 + 2*al + 1), max(T, base))
        G = Green(s, m, al, lam, d=d, c=CSTEP, extra=ydel, kend=base, kendL=kL)
        y = G.y
        kk = al*np.exp(y) + 2*al + d*np.exp(-y)
        core = np.abs(kk) <= 4*B
        w = 1.0 + np.maximum(0.0, np.minimum(np.abs(y), np.minimum(y - a0, b0 - y)))
        inside = (y >= a0) & (y <= b0)
        lw = np.log(w)
        v1, i1, j1 = G.sup_weighted(lw, inside)
        comp = (y >= np.log(1e-3)) & (y <= 2.0)
        v2, i2, j2 = G.sup_weighted(np.zeros_like(y), comp)
        v3, _, _ = G.sup_weighted(np.zeros_like(y), inside)
        v4, i4, j4 = G.sup_weighted(lw, core & inside)
        ii = [G.idx(v) for v in ydel]
        Kd = {('%g' % np.exp(ydel[k])): (float(np.exp(G.logK(ii[k], ii[k]))) if abs(y[ii[k]] - ydel[k]) < 1e-9 else None) for k in range(3)}
        K_d3_0 = float(np.exp(G.logK(ii[2], ii[3]))) if abs(y[ii[2]] - ydel[2]) < 1e-9 else None
        return dict(s=s, m=m, alpha=al, d=d, n=n, l=l, fam=fam, lam=lam, B=B, mu2_loc=lam - 4*al*al,
                    R_w=float(np.exp(v1)), R_w_over_B=float(np.exp(v1)/B), at=(float(y[i1]), float(y[j1])),
                    Rcore_over_B=float(np.exp(v4)/B), Rcore=float(np.exp(v4)), at_core=(float(y[i4]), float(y[j4])),
                    supK_core=float(np.exp(v3)), supK_comp_times_B=float(np.exp(v2)*B), at_comp=(float(y[i2]), float(y[j2])),
                    K_diag=Kd, K_d3_0=K_d3_0, Wspread=float(G.W_spread), npts=len(y), yL=float(G.yL), yR=float(G.yR),
                    a0=float(a0), b0=float(b0), sec=time.time() - t0)
    except Exception as e:
        return dict(s=s, m=m, alpha=al, d=d, n=n, fam=fam, error=repr(e))

def build_cases(mlist):
    cases = []
    for m in mlist:
        for s in (1, -1):
            lam_sync = np.array(eigs(m, s, m/2.0, m + 12, N=int(m + 100 + 2.5*m/2)))
            nstar = int(np.argmin(np.abs(lam_sync - m*m)))
            levels = sorted(set([0, 1, max(nstar - 1, 0), nstar, nstar + 1, nstar + 6]))
            for r in [1e-1, 1e-2, 1e-4, 1e-8, 1e-12, 1e-16, 1e-24]:
                d = -m*r
                for n in levels:
                    cases.append((s, m, (m + d)/2.0, d, n, 'sync-'))
            for r in [1e-2, 1e-8, 1e-16]:
                d = m*r
                for n in levels:
                    cases.append((s, m, (m + d)/2.0, d, n, 'sync+'))
            for al in [1e-1, 1e-3, 1e-6]:
                if al < m/2.0:
                    for n in [0, 1, 5]:
                        cases.append((s, m, al, 2*al - m, n, 'zero+'))
            for fr in [0.25, 0.45]:
                al = fr*m
                for n in [0, nstar]:
                    cases.append((s, m, al, 2*al - m, n, 'mid'))
            for n in [nstar + 1, nstar + 6]:
                at = trap_alpha(m, s, n)
                if at is not None:
                    cases.append((s, m, at, 2*at - m, n, 'trap'))
    return cases

if __name__ == '__main__':
    mlist = [int(v) for v in sys.argv[1].split(',')]
    out = sys.argv[2]
    CSTEP = float(sys.argv[3]) if len(sys.argv) > 3 else 0.035
    nproc = int(sys.argv[4]) if len(sys.argv) > 4 else 8
    cases = build_cases(mlist)
    # biggest first for load balance
    cases.sort(key=lambda c: -c[1])
    print('cases', len(cases), flush=True)
    with Pool(nproc) as P, open(out, 'w') as f:
        for r in P.imap_unordered(one, cases, chunksize=1):
            f.write(json.dumps(r) + '\n'); f.flush()
    print('done', flush=True)
