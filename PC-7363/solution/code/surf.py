"""Response-surface optimization of alpha_d and Sigma_d in a 4-parameter family at p clock states.
f_a = A (|a|=d);  1+B1 exp(-(a-d)/2s)+B2 exp(-(a-d)/6s)+C cos(x_a) (|a|>d), s=p/200;  psi=(A,B1,B2,C).
usage: surf.py out.jsonl N U seed Alo Ahi B1lo B1hi B2lo B2hi Clo Chi [p [KSmin]]
Designs that are already in the output file (same seed) are not repeated. The window of neighbours, W = 128 for U < 65536, allows densities up to 44. If a member needs more at a small overlap (far above its fold), it is repeated with U = 65536, W = 256 (entry U of the record)."""
import sys, json, time, multiprocessing as mp
from pdlib import *
from scipy.stats import qmc
QS = [0.95, 0.92, 0.89, 0.86, 0.83, 0.79, 0.75]
def fam(psi, p=200):
    A, B1, B2, C = psi; d = p//20; s = p/200; a = np.minimum(np.arange(p), p-np.arange(p)); x = 2*np.pi*a/p
    f = np.where(a > d, np.maximum(1+B1*np.exp(-(a-d)/(2*s))+B2*np.exp(-(a-d)/(6*s))+C*np.cos(x), 0), 0.0); f[a == d] = A; return f*p/f.sum()
def job(t):
    psi, U, seed, p, a0 = t; f = fam(psi, p); P = Pop(f, U=U, seed=seed); ab = a0; s = P.step(ab); q = s['q']; rows = []
    for Q in QS:
        n = 0
        while q > Q+0.02 and n < 100: s = P.step(ab*(1-min(0.02*n, 0.25))); q = s['q']; n += 1
        rec = []
        for it in range(26):
            e = np.clip((Q-q)/max(s['dqda'], 1e-4), -3, 3); ab += 0.3*e; al = ab+0.7*e
            try: s = P.step(al, gs=4 if it >= 9 else 0); q = s['q']
            except AssertionError:
                if U >= 65536: raise
                return job((psi, 65536, seed, p, a0))
            if it >= 9: rec.append((al, q, al*P.eG-s['lz'], P.eG))
        rows.append(np.mean(rec, 0).round(5).tolist())
    return dict(psi=[float(v) for v in psi], U=U, seed=seed, p=p, KS=ks(f)[0], rows=rows)
if __name__ == "__main__":
    out, N, U, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); b = np.array([float(v) for v in sys.argv[5:13]]).reshape(4, 2); p = int(sys.argv[13]) if len(sys.argv) > 13 else 200
    ksmin = float(sys.argv[14]) if len(sys.argv) > 14 else 0
    X = qmc.scale(qmc.Sobol(4, seed=seed).random(4096), b[:, 0], b[:, 1]); X = np.array([x for x in X if ksmin == 0 or ks(fam(x, p))[0] >= ksmin][:N]); t0 = time.time()
    done = {json.loads(l)['seed'] for l in open(out)} if __import__('os').path.exists(out) else set(); J = [t for t in [(x, U, seed*10000+i, p, 39.5 if x[0] < 3.3 else 35.) for i, x in enumerate(X)] if t[2] not in done]
    with mp.Pool(15) as pool, open(out, "a") as fh:
        for r in pool.imap_unordered(job, J): fh.write(json.dumps(r)+"\n"); fh.flush()
    print("done", N, "in", round(time.time()-t0), "s")
