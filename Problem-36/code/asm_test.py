"""controlled comparison of settings for the assembly of complete designs (no racing, 200 iterations each): asm_test.py ARCHIVE.npz OUT.json n"""
import os, sys, json, time
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def make(job):                                                                 # worker (NumPy)
    import numpy as np, screen
    f, seed, n, kw = job; z = np.load(f); Q = screen.Candidates(z['C'], z['b']); out = []
    for r in range(n):
        rng = np.random.default_rng([seed, r]); T = kw['T'] or float(rng.choice([0.4, 0.8, 1.6])); C, I, J, q, sg = Q.beam(rng, np.zeros((0, Q.b.shape[1])), np.zeros(0), 4, T=T, al=kw['al'], width=kw.get('w', 50))
        i = int(rng.integers(4)); o = [j for j in np.argsort(I) if I.max() / I[j] <= 1.5 and I[j] / I.min() <= 2.0] or [int(np.argsort(I)[2])]; i = o[rng.integers(len(o))]; p = [i] + [j for j in range(4) if j != i]; cur = np.clip(I[p] / I[i], 0.501, 1.499); cur[0] = 1
        out.append((np.r_[C[p].ravel(), cur[1:]], np.log(J)))
    return out


def main():
    import numpy as np, evo5, evo7, gen, screen
    from evo5 import Pool, make_step, le, RHO, CH
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing
    EA = le.Engine(ngk=256, nq=96, nphi=16, nth=36, ng=128, M0=5.345, K0=5.24); EB = le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, M0=5.345, K0=5.24); sA, sB = make_step(EA), make_step(EB); n = int(sys.argv[3]); PA, PB = Pool(EA, 256), Pool(EB, 192)
    def lm(X):
        F = np.zeros(len(X)); 
        for a in range(0, len(X), 256):
            PA.clear(); m = min(256, len(X) - a); PA.load(range(m), [(X[a + i], dict(tr=[]), 0) for i in range(m)])
            for _ in range(10): PA.dispatch(sA); PA.collect()
            x = np.asarray(PA.s['x'])[:m]
            for b in range(0, m, 192):
                PB.clear(); k = min(192, m - b); PB.load(range(k), [(x[b + i], dict(tr=[]), 100) for i in range(k)])
                for _ in range(10): PB.dispatch(sB); f = PB.collect()
                F[a + b:a + b + k] = f[:k]; Y[a + b:a + b + k] = np.asarray(PB.s['x'])[:k]
        return F
    z = np.load(sys.argv[1]); M = json.loads(str(z['meta'])); seen = set(); L = []; rng = np.random.default_rng(5)
    for i in np.argsort([m['F'] for m in M]):
        if M[i]['fid'] not in seen: seen.add(M[i]['fid']); L.append((z['x'][i],))
    Fk = np.array([m['F'] for m in M]); Dk = gen.desc(z['x']); SK = np.sort(Dk[:, :, 0], 1)
    os.environ['JAX_PLATFORMS'] = 'cpu'; os.environ['CUDA_VISIBLE_DEVICES'] = ''; ex = ProcessPoolExecutor(6, mp_context=multiprocessing.get_context('spawn')); res = []
    S = [dict(nf=a, tol=b, nr=c, nl=d, al=e, T=f) for a, b, c, d, e, f in ((300, .15, 600, 400, 0, 0), (300, .15, 600, 400, 1, 0), (600, .1, 700, 900, 0, 0), (600, .1, 700, 900, 1, 0), (300, .1, 0, 0, 0, 0), (300, .1, 0, 0, 1, 0), (100, .1, 0, 0, 0.5, 0), (300, .1, 0, 1500, 0.5, 0), (300, .1, 0, 0, 0.5, 0.3), (300, .1, 0, 0, 0.5, 2.0))]
    for k, s in enumerate(S):
        lib = evo7.library(L[:s['nf']], s['tol'])[0]; C = list(lib) + [gen.rigid(rng, lib[rng.integers(len(lib))], 0.15, 0.3) for _ in range(s['nl'])]; p = evo7.starts.draw_params(rng); C += [gen.coil_random(rng, str(rng.choice(list('MSEDWPH'))), dict(p, big=0.5)) for _ in range(s['nr'])]
        C = np.array(C); f = '/workspace/runs/asm_cand_%d.npz' % k; np.savez(f, C=C, b=screen.bn_gpu(C)); t = time.time(); R = sum(ex.map(make, [(f, [k, j], n // 12, s) for j in range(12)]), []); tc = time.time() - t; X = np.array([r[0] for r in R]); jl = np.array([r[1] for r in R]); Y = np.zeros_like(X); t = time.time(); F = lm(X); os.remove(f)
        D = gen.desc(Y); nov = np.zeros(len(F))
        for i in range(len(F)):
            q = np.where(np.abs(SK - np.sort(D[i, :, 0])).max(1) < 0.25)[0]; nov[i] = gen.ddist(D[i], Dk[q]).min() > 0.25 if len(q) else 1
        g = lambda t, w: 1000 * ((F < t) & w).mean(); a = np.ones(len(F), bool); v = nov > 0; res.append(dict(s, pool=len(C), F=F.tolist(), jl=jl.tolist(), novel=nov.tolist()))
        print(s, 'pool', len(C), 'log J_lin %.2f' % np.median(jl), 'per 1000: F<-20.8 %.0f <-21.1 %.0f <-21.4 %.0f | novel: <-20.8 %.0f <-21.1 %.0f <-21.4 %.1f' % (g(-20.8, a), g(-21.1, a), g(-21.4, a), g(-20.8, v), g(-21.1, v), g(-21.4, v)), 'corr(jl,F) %.2f' % np.corrcoef(jl, np.clip(F, -23, -12))[0, 1], 'best', np.round(np.sort(F)[:3], 2), 'cpu %.0f gpu %.0f s' % (tc, time.time() - t), flush=True)
    json.dump(res, open(sys.argv[2], 'w'))


if __name__ == '__main__': main()
