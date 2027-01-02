"""NON-rigorous falsification search in the terminal boxes my rigorous checker left INCONCLUSIVE.
Random det-1 points in (a) the whole pre-box and (b) the sub-box where my checker stopped.  At each point:
float evaluation of the truncated split sums (vectors q <= 8, planes A <= 3.2 found at the sub-box centre;
dropping charges only lowers F) and of the competitor hypotheses I can check cheaply: pivot ordering,
least area A = sqrt(p0 p1) in (151/128, 327/250) and no smaller plane on either side (among listed planes),
systole > max(Qs, 4A^4/9) on both sides, paired trace > 10.76 for all 13,877 D centres.  (Mirror and parity
conditions are NOT imposed, so the searched set is larger than the competitor set.)
Reports min over accepted points of F - v+.   usage: falsify.py RESULTS.jsonl SAMPLE_DUMP_DIR OUT.jsonl NPTS SEED JOBS"""
import sys, os, json, math
import numpy as np
from multiprocessing import Pool
from scipy.special import gammaincc, gamma, exp1
sys.path.insert(0, os.path.dirname(__file__))
from lattice import short_vectors, saturated_planes
from pathlib import Path
RES, OUTD, OUT, NP, SEED, JOBS = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
AX = [(0,1),(0,2),(0,3),(0,4),(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)]
UNI = [(a,b) for a in range(5) for b in range(a,5)]
VP = {'E3': 68.831070127, 'W': 26.231529092}; QS = {'E3': 79 / 64, 'W': 159 / 128}
def J(u, x):
    if u > 0: return gammaincc(u, x) * gamma(u) * x ** (-u)
    if u == 0: return exp1(x)
    return np.exp(-x) - x * exp1(x)          # u = -1
def K(name, t):
    pi = math.pi
    if name == 'KH3': x = pi * t; return J(1, x) - J(1.5, x) / 4
    if name == 'KG3': x = pi * t; return J(1.5, x) - J(1, x) / 4
    if name == 'KH1': return J(2.5, pi * t)
    if name == 'KG1': return J(0, pi * t)
    if name == 'PG3': return 2 / t * J(4, 2 * pi * t)
    if name == 'PH3': return 2 / t * J(-1, 2 * pi * t)
def sig(j): return sum(d for d in range(1, j + 1) if j % d == 0)
CST = None; F0 = F1 = None
def init():
    global CST, F0, F1
    import energy_arb as E, iv_box as I
    CST = dict(c3=float(E.C3.mid()), n3=float(E.N3.mid()), c1=float(E.C1.mid()), x5=float(E.XI5.mid()), z5=float(E.ZETA5.mid()))
    D = Path(__file__).resolve().parent.parent / 'clean/solution/data/pivot_charts'
    c, aux, _, _ = I.load_centres(str(D / '14_0_0_least/input.txt'), str(D / 'aux_centers.bin'))
    F0 = np.array([x.f0 for x in c + aux]); F1 = np.array([x.f1 for x in c + aux])
def points(rng, pl, ph, sl, sh, n):
    out = []; tries = 0
    lpl, lph = np.log(pl), np.log(ph)
    while len(out) < n and tries < 200 * n:
        tries += 1
        t = rng.uniform(lpl, lph); t -= t.mean()
        if np.all(t >= lpl - 1e-15) and np.all(t <= lph + 1e-15):
            out.append((np.exp(t), rng.uniform(sl, sh)))
    return out
def gram(p, s):
    N = np.eye(5)
    for k, (i, j) in enumerate(AX): N[i, j] = s[k]
    return N.T @ np.diag(p) @ N
def evaluate(obj, need, pts, Gc):
    Gci = np.linalg.inv(Gc)
    V = [np.array(short_vectors(M, 8.0), float) for M in (Gc, Gci)]
    P = []
    for M in (Gc, Gci):
        d = saturated_planes(M, 3.2, vecs=short_vectors(M, 3.2 ** 2 / 1.1 + 1.0))
        keys = list(d.keys())
        P.append((np.array([d[k][0] for k in keys], float), np.array([d[k][1] for k in keys], float),
                  np.array([k == (1, 0, 0, 0, 0, 0, 0, 0, 0, 0) for k in keys])))
    nvalid = 0; minF = {o: math.inf for o in need}; why = {}
    for p, s in pts:
        G = gram(p, s); GG = (G, np.linalg.inv(G))
        A = math.sqrt(p[0] * p[1])
        def rej(k): why[k] = why.get(k, 0) + 1
        if not (p[1] >= .75 * p[0] and p[2] >= 1 and p[3] >= .75 * p[2] and p[4] >= .75 * p[3] and 151 / 128 < A < 327 / 250): rej('pivots'); continue
        q = [np.einsum('ij,jk,ik->i', V[k], GG[k], V[k]) for k in (0, 1)]
        if min(q[0].min(), q[1].min()) <= max(QS[obj], 4 * A ** 4 / 9): rej('systole'); continue
        ar = []
        for k in (0, 1):
            a, b, is01 = P[k]; g = GG[k]
            aa = np.einsum('ij,jk,ik->i', a, g, a); bb = np.einsum('ij,jk,ik->i', b, g, b); ab = np.einsum('ij,jk,ik->i', a, g, b)
            ar.append(np.sqrt(np.maximum(aa * bb - ab * ab, 0)))
        if (ar[0][~P[0][2]] < A * (1 - 1e-12)).any() or (ar[1] < A * (1 - 1e-12)).any(): rej('least_area'); continue
        g0 = np.array([G[a, b] for a, b in UNI]); g1 = np.array([GG[1][a, b] for a, b in UNI])
        if (F0 @ g0 + F1 @ g1).min() <= 10.76: rej('Dtrace'); continue
        nvalid += 1
        for o in need:
            S3 = S1 = 0.0
            for k in (0, 1):
                S3 += K('KH3' if k == o else 'KG3', q[k]).sum()
                if obj == 'W': S1 += K('KH1' if k == o else 'KG1', q[k]).sum()
                kp = 'PH3' if k == o else 'PG3'
                for j in range(1, 4):
                    x = j * ar[k]; m = x <= 3.2
                    if m.any(): S3 += sig(j) * K(kp, x[m]).sum()
            E3v = (S3 + CST['c3']) / CST['n3']
            F = E3v if obj == 'E3' else CST['z5'] * ((S1 + CST['c1']) / CST['x5'] + math.pi / 15 * E3v)
            minF[o] = min(minF[o], F - VP[obj])
    return nvalid, {str(o): v for o, v in minF.items()}, why
def box_of(r):
    f = (OUTD / r['forest'] / r['record']).with_suffix('.iv')
    for line in f.read_text().split('\n'):
        t = line.split()
        if t and t[0] == 'B' and int(t[1]) == r['ordinal']:
            v = [float.fromhex(x) for x in t[5:65]]; return v[:15], v[15:30]
def work(r):
    obj = 'W' if r['forest'] == 'Wilson' else 'E3'
    f = r['mine']['fail']; rng = np.random.default_rng([SEED, r['ordinal'], len(r['record'])])
    res = dict(forest=r['forest'], record=r['record'], ordinal=r['ordinal'], code=r['their']['code'], level=r['their']['level'])
    lo, hi = box_of(r)
    for tag, (pl, ph, sl, sh) in (('prebox', (np.array(lo[:5]), np.array(hi[:5]), np.array(lo[5:]), np.array(hi[5:]))),
                                   ('failsub', tuple(map(np.array, (f['pl'], f['ph'], f['sl'], f['sh']))))):
        pts = points(rng, pl, ph, sl, sh, NP)
        pc = np.sqrt(pl * ph); pc /= np.prod(pc) ** 0.2
        Gc = gram(pc, (sl + sh) / 2)
        nv, mf, why = evaluate(obj, [0, 1], pts, Gc) if pts else (0, {}, {})
        res[tag] = dict(npts=len(pts), nvalid=nv, minF_minus_vplus=mf, rejected=why)
    return res
if __name__ == '__main__':
    R = [json.loads(l) for l in open(RES) if l.strip()]
    R = [r for r in R if r['mine'].get('status') == 'INCONCLUSIVE' and r['mine'].get('fail')]
    done = set()
    if OUT.exists():
        done = {(d['forest'], d['record'], d['ordinal']) for d in map(json.loads, open(OUT)) }
    R = [r for r in R if (r['forest'], r['record'], r['ordinal']) not in done]
    print('boxes', len(R), flush=True)
    with Pool(JOBS, initializer=init) as pool, open(OUT, 'a') as fo:
        for x in pool.imap_unordered(work, R):
            fo.write(json.dumps(x) + '\n'); fo.flush(); print(json.dumps(x), flush=True)
