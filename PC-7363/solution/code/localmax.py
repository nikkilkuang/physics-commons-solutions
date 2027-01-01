"""How far below the true maximum of B_l is the end point of ubmax.py (whose ascent direction leaves out the dependence of P_l on f)?
Newton steps for B_l on f = f0 exp(sum_j c_j phi_j): the full derivative is taken from differences with common random numbers.
phi_j: contact bin | next bins | exp(-u/s) for s=.05,.2,.6,2 (u=(|x|-theta)/theta) | cos x | cos 2x | bin at 2 theta | bins at all multiples of theta >= 2.
With DAMP=1 in the environment every Newton step is followed by a line search along it (fractions .15, .3, .5, .75, 1 with common random numbers; the best one is taken, or no step if none is better).
usage: localmax.py p alpha l t U nseeds steps nproc out [in.jsonl ...] ; start = f_l (f_l/f_{l-1})^t with the ubmax.py end points f_l of B_l and f_{l-1} of B_{l-1} (t=0: end point for l); t=best: the stored weight with the largest B_l"""
import sys, os, json, time, numpy as np
from multiprocessing import Pool
from blib import *
p, alpha, l, t, U, ns, steps, nproc, out = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), sys.argv[4], int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8]), sys.argv[9]
R = [json.loads(x) for fn in (sys.argv[10:] or ["../runs/ubmax.jsonl"]) for x in open(fn)]; R = [r for r in R if r["p"] == p and r.get("qd", 20) == 20 and abs(r["alpha"]-alpha) < 1e-6]
full = lambda h: np.r_[h, h[1:-1][::-1]]; best = lambda k: full(np.array(max([r for r in R if r["l"] == k], key=lambda r: r["B"][k])["f"])); d = p//20
f0 = best(l) if t != "best" else full(np.array(max([r for r in R if len(r["B"]) > l], key=lambda r: r["B"][l])["f"])); al = f0 > 0; L = np.zeros(p); L[al] = np.log(f0[al])
if t not in ("best", "0"): g0 = best(l-1); L[al] += float(t)*(np.log(f0[al])-np.log(g0[al]))
a = np.minimum(np.arange(p), p-np.arange(p)); u = (a-d)/d; ind = lambda s: np.isin(a, s).astype(float)
PHI = [ind([d]), ind([d+1]), ind([d+2]), ind([d+3])]+[np.where(a > d, np.exp(-np.maximum(u, 0)/s), 0) for s in (.05, .2, .6, 2)]+[np.cos(2*np.pi*a/p), np.cos(4*np.pi*a/p), ind([2*d]), ind([k*d for k in range(2, 11)])]
NAM = ["contact", "next", "next2", "next3", "e.05", "e.2", "e.6", "e2", "cos", "cos2", "2theta", "multiples"]
if p < 800: del PHI[2:5], NAM[2:5]                   # not resolved there
n = len(PHI); PHI = np.array(PHI)*al
def W(c, L=None): f = np.where(al, np.exp(np.clip(L+c@PHI, -30, 30)), 0); return f/f.mean()
def ev(job): c, L, s = job; r = bounds(W(c, L), alpha, l, U, s)[l]; return r["B"], r["err"]
if __name__ == "__main__":
    t0 = time.time(); f = W(np.zeros(n), L); print("p=%d alpha=%.2f l=%d t=%s start: contact %.2f contact mass %.4f" % (p, alpha, l, t, f[d], 2*f[d]/p), flush=True)
    with Pool(nproc) as pool:
        for st in range(steps+1):
            fr = np.array(pool.map(ev, [(np.zeros(n), L, 9000+100*st+s) for s in range(3*ns)])); m = fr[:, 0].mean(); er = max(fr[:, 0].std(ddof=1), fr[:, 1].mean())/(3*ns)**.5; f = W(np.zeros(n), L)
            print("  step %d: B_%d = %.4f(%.4f)  contact %.2f, next %.2f %.2f %.2f, min %.2g  t %.0f" % (st, l, m, er, f[d], f[d+1], f[d+2], f[d+3], f[al].min(), time.time()-t0), flush=True)
            open(out, "a").write(json.dumps(dict(p=p, qd=20, alpha=alpha, l=l, start="localmax t=%s step %d" % (t, st), U=U, B=[-9]*l+[m], err=[0]*l+[er], KS=ks(f)[0], f=[round(float(x), 5) for x in f[:p//2+1]]))+"\n")
            if st == steps: break
            h = np.array([min(.6, (.012/(alpha/2*max(np.mean(f*q*q)-np.mean(f*q)**2, 1e-9)))**.5) for q in PHI]); E = np.eye(n)*h
            C = [np.zeros(n)]+[s*E[i] for i in range(n) for s in (1, -1)]+[s*(E[i]+E[j]) for i in range(n) for j in range(i) for s in (1, -1)]
            V = np.array(pool.map(ev, [(c, L, 100*st+s+1) for s in range(ns) for c in C], chunksize=1))[:, 0].reshape(ns, -1); V -= V[:, :1]; v = V.mean(0); X = np.array(C)
            cols = [X[:, i]/h[i] for i in range(n)]+[X[:, i]*X[:, j]/h[i]/h[j] for i in range(n) for j in range(i+1)]; A = np.array(cols).T; y = np.linalg.lstsq(A, v, rcond=None)[0]; g = y[:n]; H = np.zeros((n, n)); k = n
            for i in range(n):
                for j in range(i+1): H[i, j] += y[k]; H[j, i] += y[k]; k += 1
            ge = np.array([np.linalg.lstsq(A, x, rcond=None)[0][:n] for x in V]).std(0, ddof=1)/ns**.5; w, Q = np.linalg.eigh(H); w = np.minimum(w, -.004); s = -Q@((Q.T@g)/w); s = np.clip(s, -3, 3)
            print("     gradient (per step h) "+"  ".join("%s %.4f(%.4f)" % (NAM[i], g[i], ge[i]) for i in range(n))+"\n     predicted gain %.4f, move "%(-.5*np.sum((Q.T@g)**2/w))+" ".join("%s %+.2f" % (NAM[i], s[i]*h[i]) for i in range(n)), flush=True)
            if os.environ.get("DAMP"):
                T = (0, .15, .3, .5, .75, 1); q = np.array(pool.map(ev, [(t_*s*h, L, 5000+100*st+k) for k in range(2*ns) for t_ in T], chunksize=1))[:, 0].reshape(2*ns, -1); q = q-q[:, :1]; m_ = q.mean(0); e_ = q.std(0, ddof=1)/(2*ns)**.5; j = int(np.argmax(m_)); s = s*T[j]
                print("     line search: "+"  ".join("%g: %+.4f(%.4f)" % (T[i], m_[i], e_[i]) for i in range(len(T)))+"  -> %g" % T[j], flush=True)
            L = L+(s*h)@PHI
