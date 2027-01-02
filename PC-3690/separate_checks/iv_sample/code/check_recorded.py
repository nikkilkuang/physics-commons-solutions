"""Rigorous (Arb) re-evaluation of the run's OWN final inequalities for sampled terminals.
Each S line (written by my instrumentation just before Frame::direct / MarkedVertices::check return true)
holds the run's claim   max_{box, det G = 1}  tr(T0 G) + tr(T1 G^{-1}) + sum_j a_j log p_j + sum_k a_{5+k} N_k  <  c .
I (i) check T0, T1 positive semidefinite exactly (all principal minors >= 0, rational arithmetic), which makes the function separately convex in
each shear and convex in log p, so the max is at (1024 shear corners) x (vertices of the det-1 pivot
polytope); (ii) evaluate all of them in Arb (iv2.BoxMax) and compare with c.  This checks the run's
binary64 arithmetic and its a priori guards, NOT the derivation of (T0, T1, c) from the energy.
usage: check_recorded.py CLEAN_OUT SAMPLE.json OUT.jsonl JOBS"""
import sys, os, json, math
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(__file__))
from pathlib import Path
from flint import arb, arb_mat
OUT, SAMPLE, RES, JOBS = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), int(sys.argv[4])
AX = [(0,1),(0,2),(0,3),(0,4),(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)]
def pd_arb(T):
    """exact PSD test of the recorded binary64 matrix: every principal minor >= 0 (31 minors, rationals)."""
    from fractions import Fraction
    from itertools import combinations
    A = [[Fraction(x) for x in r] for r in T]
    if all(x == 0 for r in A for x in r): return 'zero'
    def det(M):
        n = len(M); M = [r[:] for r in M]; d = Fraction(1)
        for i in range(n):
            p = next((k for k in range(i, n) if M[k][i] != 0), None)
            if p is None: return Fraction(0)
            if p != i: M[i], M[p] = M[p], M[i]; d = -d
            d *= M[i][i]
            for k in range(i + 1, n):
                f = M[k][i] / M[i][i]
                for j in range(i, n): M[k][j] -= f * M[i][j]
        return d
    mins = [det([[A[i][j] for j in S] for i in S]) for k in range(1, 6) for S in combinations(range(5), k)]
    if any(m < 0 for m in mins): return 'not_psd'
    return 'pd' if det(A) > 0 else 'psd_singular'
def work(job):
    import iv2
    forest, rec, ords = job
    f = (OUT / forest / rec).with_suffix('.iv')
    res = []; T = {}
    for line in f.read_text().split('\n'):
        t = line.split()
        if not t: continue
        if t[0] == 'T' and int(t[1]) in ords: T[int(t[1])] = t
        if t[0] != 'S' or int(t[1]) not in ords: continue
        o = int(t[1]); c = float(t[2]); ms = float(t[3]); ha = int(t[4])
        vals = [float.fromhex(x) for x in t[5:]]
        T0 = [vals[5 * a:5 * a + 5] for a in range(5)]; T1 = [vals[25 + 5 * a:25 + 5 * a + 5] for a in range(5)]
        aff = vals[50:65] if ha else [0.0] * 15
        box = vals[65:95] if ha else vals[50:80]
        lo, hi = box[:15], box[15:]
        sym = all(T0[a][b] == T0[b][a] and T1[a][b] == T1[b][a] for a in range(5) for b in range(5))
        psd = (pd_arb(T0), pd_arb(T1))
        bm = iv2.BoxMax(lo[:5], hi[:5], lo[5:], hi[5:])
        r = dict(forest=forest, record=rec, ordinal=o, c=c, their_margin=ms, has_aff=ha, sym=sym, psd=psd, nv=bm.nv)
        if bm.nv == 0: r['status'] = 'EMPTY_BOX'; res.append(r); continue
        tq = arb_mat([[arb(T0[a][b])] for a, b in iv2.UNI]); sq = arb_mat([[arb(T1[a][b])] for a, b in iv2.UNI])
        A = arb_mat(5, 1024); B = arb_mat(5, 1024)
        for i in range(5):
            ai = bm.R[i] * tq; bi = bm.C[i] * sq
            for k in range(1024): A[i, k] = ai[k, 0]; B[i, k] = bi[k, 0]
        V = bm.V0 * A + bm.V1 * B
        shear = [sum((arb(aff[5 + k]) * arb(hi[5 + k] if m >> k & 1 else lo[5 + k]) for k in range(10)), arb(0)) for m in range(1024)]
        logs = [sum((arb(aff[j]) * bm.V0[w, j].log() for j in range(5)), arb(0)) for w in range(bm.nv)]
        best = None
        for w in range(bm.nv):
            for m in range(1024):
                x = V[w, m] + shear[m] + logs[w]
                best = x if best is None else best.max(x)   # arb max: encloses the max of the two
        marg = arb(c) - best
        r.update(arb_margin_lower=float(marg.lower()), arb_max_upper=float(best.upper()),
                 guard_slack=float(marg.lower()) - ms)
        r['status'] = 'PASS' if marg.lower() > 0 and sym and psd[0] != 'not_psd' and psd[1] != 'not_psd' else 'FAIL'
        res.append(r)
    seen = {r['ordinal'] for r in res}
    for o in ords - seen:
        tl = T.get(o)
        res.append(dict(forest=forest, record=rec, ordinal=o, status='NO_S_LINE', code=int(tl[4]) if tl else None))
    return res
if __name__ == '__main__':
    sample = json.loads(SAMPLE.read_text()); jobs = []
    done = set()
    if RES.exists(): done = {(d['forest'], d['record']) for d in map(json.loads, open(RES))}
    for forest, v in sample['forests'].items():
        by = {}
        for s in v['samples']: by.setdefault(s['record'], set()).add(s['local'])
        for rec, ords in by.items():
            if (forest, rec) in done: continue
            if (OUT / forest / rec).with_suffix('.iv').exists(): jobs.append((forest, rec, ords))
    print('records', len(jobs), flush=True)
    with Pool(JOBS) as pool, open(RES, 'a') as fo:
        for rr in pool.imap_unordered(work, jobs):
            for r in rr: fo.write(json.dumps(r) + '\n')
            fo.flush()
            print(' '.join('%s:%s:%s' % (r['ordinal'], r['status'], r.get('arb_margin_lower')) for r in rr), flush=True)
