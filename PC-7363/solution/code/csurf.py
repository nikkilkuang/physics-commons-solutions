"""Response-surface design in the continuum family cfam.py. usage: csurf.py out N U seed p l Blo Bhi B1lo B1hi B2lo B2hi Clo Chi KSmin a0 [q]"""
import sys, json, time, multiprocessing as mp
from pdlib import *
from cfam import cfam
from scipy.stats import qmc
QS = [0.95, 0.92, 0.89, 0.86, 0.83, 0.79, 0.75]
def job(t):
    psi, U, seed, p, l, a0, qd = t; f = cfam(psi, p, l, qd); P = Pop(f, U=U, seed=seed); ab = a0; s = P.step(ab); q = s['q']; rows = []
    for Q in QS:
        n = 0
        while q > Q+0.02 and n < 100: s = P.step(ab*(1-min(0.02*n, 0.25))); q = s['q']; n += 1
        rec = []
        for it in range(26):
            e = np.clip((Q-q)/max(s['dqda'], 1e-4), -3, 3); ab += 0.3*e; al = ab+0.7*e; s = P.step(al, gs=4 if it >= 9 else 0); q = s['q']
            if it >= 9: rec.append((al, q, al*P.eG-s['lz'], P.eG))
        rows.append(np.mean(rec, 0).round(5).tolist())
    return dict(psi=[float(v) for v in psi], U=U, seed=seed, p=p, l=l, qd=qd, KS=ks(f)[0], rows=rows)
if __name__ == "__main__":
    out, N, U, seed, p, l = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6]); b = np.array([float(v) for v in sys.argv[7:15]]).reshape(4, 2)
    ksmin, a0 = float(sys.argv[15]), float(sys.argv[16]); qd = int(sys.argv[17]) if len(sys.argv) > 17 else 20
    X = qmc.scale(qmc.Sobol(4, seed=seed).random(4096), b[:, 0], b[:, 1]); X = np.array([x for x in X if ks(cfam(x, 400 if qd == 20 else 20*qd, l, qd))[0] >= ksmin][:N]); t0 = time.time(); print("designs", len(X), flush=True)
    with mp.Pool(15) as pool, open(out, "a") as fh:
        for r in pool.imap_unordered(job, [(x, U, seed*10000+i, p, l, a0, qd) for i, x in enumerate(X)]): fh.write(json.dumps(r)+"\n"); fh.flush()
    print("done", N, "in", round(time.time()-t0), "s")
