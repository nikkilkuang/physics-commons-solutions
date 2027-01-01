"""Ascent of B_l (alpha; f) over all occupied bins with the full derivative (fullgrad.py: explicit part and the implicit part through P_l), with a line search on B_l itself (kernel bl.c, common random numbers).
Every step: gradient from GM x ns seeds (environment GM, default 1) -> direction v = p dB_l/df / alpha (natural gradient, as in ubmax.py; mixed with the previous direction by the Polak-Ribiere rule) -> B_l at f exp(t v) for several t with 2 ns seeds -> best t. The run ends when no t gives a gain larger than its error in two consecutive steps.
usage: ubfull.py p alpha l U ns steps nproc eps K out in.jsonl [in.jsonl ...]     K: number of implicit terms used (<= l).  Start: the stored weight with the largest B_l at (p, alpha), or the file in the environment variable START (npy).
       ubfull.py test p alpha l U ns nproc eps in.jsonl ...     derivative along the direction of every part of the gradient: predicted against finite differences.  The directions come from the first half of the GM x ns seeds, the
       predictions from the second half (from the same seeds the noise of a direction would count as signal).  Environment LABEL: only weights whose start label begins like this
Rows appended to out: B_l with new seeds after every step (format of ub3loc.jsonl)."""
import os, sys, json, time, numpy as np
from multiprocessing import Pool
from fullgrad import *
full = lambda h: np.r_[h, h[1:-1][::-1]]
def best(files, p, alpha, l, label=""):
    R = [json.loads(x) for fn in files for x in open(fn)]; return max([r for r in R if r["p"] == p and r.get("qd", 20) == 20 and abs(r["alpha"]-alpha) < 1e-6 and len(r["B"]) > l and str(r["start"]).startswith(label)], key=lambda r: r["B"][l])
def ev(a): f, al, l, U, sd = a; r = bounds(f/f.mean(), al, l, U, sd)[l]; return r["B"], r["err"]
def gr(a): return fullgrad(*a)
def move(f, v): h = np.where(f > 0, f*np.exp(np.clip(v, -1.5, 1.5)), 0); return h/h.mean()
def center(f, g): g = np.where(f > 0, g, 0); return np.where(f > 0, g-np.sum(f*g)/np.sum(f), 0)
def damp(f, G, n=8):
    """mean of the gradients G (one row per seed); the noise is concentrated in a few smooth modes: the components of the mean along the n largest noise modes are multiplied by max(0, 1 - 2 variance/component^2)"""
    r = np.sqrt(f/len(f)); y = G*r; m = y.mean(0); S, V = np.linalg.svd((y-m)/np.sqrt(len(G)*(len(G)-1)), full_matrices=False)[1:]; c = V[:n]@m; w = np.maximum(0, 1-2*S[:n]**2/np.maximum(c**2, 1e-300)); m = m-((1-w)*c)@V[:n]
    return center(f, np.where(f > 0, m/np.where(f > 0, r, 1), 0)), w
GM = int(os.environ.get('GM', 1))
if __name__ == "__main__":
    t0 = time.time()
    if sys.argv[1] == "test":
        p, alpha, l, U, ns, nproc, eps = int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), float(sys.argv[8]); r0 = best(sys.argv[9:], p, alpha, l, os.environ.get("LABEL", "")); f = full(np.array(r0["f"])); f = f/f.mean()
        with Pool(nproc) as pool:
            R = pool.map(gr, [(f, alpha, l, U, 300+s, eps) for s in range(GM*ns)], chunksize=1); nh = len(R)//2; m = combine(f, R[:nh]).mean(0); G = combine(f, R[nh:]); V = [y/np.sqrt(np.mean(f*y*y)) for y in list(m)+[m.sum(0)]]
            print("p=%d alpha=%g l=%d %s, U=%d x %d (directions) and x %d (predictions), eps=%g; rms of the parts of p dB/df/alpha: %s   t %.0f" % (p, alpha, l, r0["start"], U, nh, len(G), eps, " ".join("%.4f" % (np.sqrt(np.mean(f*y*y))/alpha) for y in m), time.time()-t0), flush=True); S = (.02, .04)
            Q = np.array(pool.map(ev, [(move(f, sg*s*v), alpha, l, U, 800+k) for v in V for s in S for sg in (1, -1) for k in range(4*ns)], chunksize=1))[:, 0].reshape(len(V), len(S), 2, 4*ns); D = (Q[:, :, 0]-Q[:, :, 1])/2/np.array(S)[None, :, None]
            for j, v in enumerate(V):
                pr = np.array([[np.mean(f*v*g[k]) for k in range(l+1)] for g in G]); c = np.cumsum(pr, 1); x = D[j].mean(1); ex = D[j].std(1, ddof=1)/(4*ns)**.5; r = (4*D[j][0]-D[j][1])/3
                print("  along part %d (0: explicit, k: implicit, l+1: sum): predicted with k <= 0,1,..: %s ; measured s=.02 %.3f(%.3f), s=.04 %.3f(%.3f), s->0 %.3f(%.3f)" % (j, " ".join("%.3f(%.3f)" % (a, b) for a, b in zip(c.mean(0), c.std(0, ddof=1)/len(G)**.5)), x[0], ex[0], x[1], ex[1], r.mean(), r.std(ddof=1)/(4*ns)**.5), flush=True)
        sys.exit()
    p, alpha, l, U, ns, steps, nproc, eps, K, out = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), float(sys.argv[8]), int(sys.argv[9]), sys.argv[10]
    if "START" in os.environ: f = np.load(os.environ["START"]); lab = os.path.basename(os.environ["START"])
    else: r0 = best(sys.argv[11:], p, alpha, l); f = full(np.array(r0["f"])); lab = r0["start"]
    f = f/f.mean(); d = p//20; T = np.array([0, .4, .8, 1.5, 2.5, 4., 6.]); v0 = g0 = None; bad = 0; print("p=%d alpha=%g l=%d start %s U=%d ns=%d eps=%g K=%d" % (p, alpha, l, lab, U, ns, eps, K), flush=True)
    with Pool(nproc) as pool:
        for st in range(steps+1):
            z = np.array(pool.map(ev, [(f, alpha, l, U, 9000+100*st+s) for s in range(4*ns)], chunksize=1)); m = z[:, 0].mean(); er = max(z[:, 0].std(ddof=1), z[:, 1].mean())/(4*ns)**.5
            print("  step %d: B_%d = %.4f(%.4f), contact %.2f %.2f %.2f %.2f, empty %d, min %.2g  t %.0f" % (st, l, m, er, f[d], f[d+1], f[d+2], f[d+3], int((f[d:p//2+1] == 0).sum()), f[f > 0].min(), time.time()-t0), flush=True)
            open(out, "a").write(json.dumps(dict(p=p, qd=20, alpha=alpha, l=l, start="fullgrad(%s) step %d" % (lab, st), U=U, B=[-9]*l+[m], err=[0]*l+[er], KS=ks(f)[0], f=[round(float(x), 5) for x in f[:p//2+1]]))+"\n")
            if st == steps or bad == 2: break
            G = combine(f, pool.map(gr, [(f, alpha, l, U, 100*st+s+1, eps) for s in range(GM*ns)], chunksize=1))[:, :K+1].sum(1)/alpha; G = np.array([sym(x) for x in G]); g, w_ = damp(f, G); A, B = G[::2].mean(0), G[1::2].mean(0); sig = np.mean(f*A*B); noi = np.mean(f*G.var(0, ddof=1))/len(G)
            be = 0 if g0 is None or bad else float(np.clip(np.mean(f*g*(g-g0))/np.mean(f*g0*g0), 0, 1.5)); v = g if v0 is None else g+be*v0
            if np.mean(f*v*g) <= 0: v = g; be = 0
            v = center(f, v); q = np.array(pool.map(ev, [(move(f, t*v), alpha, l, U, 5000+100*st+k) for k in range(2*ns) for t in T], chunksize=1))[:, 0].reshape(2*ns, -1); q = q-q[:, :1]; a, e = q.mean(0), q.std(0, ddof=1)/(2*ns)**.5
            c = np.polyfit(T[1:], a[1:]/T[1:], 2, w=T[1:]/np.maximum(e[1:], 1e-5)); tt = np.linspace(0, T[-1], 601); y = tt*np.polyval(c, tt); j = int(np.argmax(y)); jt = int(np.argmax(a)); t_ = tt[j] if y[j] > 0 and a[jt] > 0 else 0.; gain = y[j]
            print("     gradient: mean square %.2e (noise %.1e), weights of the noisiest modes %s, beta %.2f; line search %s -> t = %.2f, gain %.4f(%.4f)" % (sig, noi, " ".join("%.1f" % x for x in w_[:5]), be, "  ".join("%g: %+.4f" % (x, w) for x, w in zip(T[1:], a[1:])), t_, gain, e[jt] if jt else 0), flush=True)
            bad = bad+1 if gain < max(e[max(jt, 1)], .0005) else 0; f = move(f, t_*v) if t_ > 0 else f; v0, g0 = (v, g) if t_ > 0 else (None, None)
