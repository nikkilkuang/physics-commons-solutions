"""racing of long descents (polish7) over many start designs: asynchronous successive halving.  Any number of processes may share OUT.
usage: CUDA_VISIBLE_DEVICES=g python race7.py OUT HOURS POOL...      POOL: pool:FILE.npz (from balanced_pool.py: x, F, cls, src; class-balanced), or x-file (.npz with x, F; sorted by F here) or coils.json / x.npy (single design)
Rungs of ITS iterations with the smooth contact model; a finished design goes on if it is among the best 1/ETA of its rung (score: log J, extrapolated by the change over the second half of the rung).
From rung EX on the design is finished with check.py's polygons and registered if it is a new best.   Files: OUT/pool.npz (start designs), OUT/d_<id>.npz (state, history), OUT/rows.jsonl (one line per finished rung)."""
import os, sys, json, time, fcntl, glob
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '1')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
ITS = [int(v) for v in os.environ.get('ITS', '120,240,480,960,1920,3840,7680').split(',')]; ETA = float(os.environ.get('ETA', '3')); EX = int(os.environ.get('EX', '2')); NMAX = int(os.environ.get('NMAX', '800'))


def prep(x, vmax=3.6):
    """coils that run faster than check.py allows (4 m per radian; the coarse search did not know this limit) get another parametrisation of the same curve: the one with the smallest refit error"""
    import repar
    x = np.array(x, float).copy(); C = x[:396].reshape(4, 3, 33); ch = []
    for i in range(4):
        if np.linalg.norm(repar.ev(C[i], repar.t, 1), axis=1).max() <= vmax: continue
        best = None; P = repar.ev(C[i], repar.t)[::2]
        for al in (0.75, 0.6, 0.45, 0.3, 0.2, 0.1, 0.0):
            c = repar.repar(C[i], al); v = np.linalg.norm(repar.ev(c, repar.t, 1), axis=1); e = np.sqrt(((repar.ev(c, repar.t)[::32][:, None] - P[None]) ** 2).sum(-1)).min(1).max()
            if v.max() < vmax and v.min() > 0.12 and (best is None or e < best[0]): best = (e, al, c)
        if best: C[i] = best[2]; ch.append('%d:%.2f:%.1fmm' % (i, best[1], 1e3 * best[0]))
    return x, ' '.join(ch)


def rows(out):
    f = out + '/rows.jsonl'; return [json.loads(l) for l in open(f)] if os.path.exists(f) else []


def pick(out, n, cls=None):
    """next job (id, rung): promotion if possible, otherwise the next new design.  Called under the lock.
    With classes: every class runs its own successive halving; the class with the smallest number of iterations per weight (env CLW, json) is served next."""
    R = rows(out); c = out + '/claims.jsonl'; C = [json.loads(l) for l in open(c)] if os.path.exists(c) else []; now = time.time()
    if cls is not None:
        w = json.loads(os.environ.get('CLW', '{}')); dn = {(r['id'], r['rung']) for r in R}; spent = {l: 0.0 for l in set(cls)}
        for r in R: spent[cls[r['id']]] += ITS[r['rung']]
        for q in C:
            if (q['id'], q['rung']) not in dn and now - q['t'] < q['limit']: spent[cls[q['id']]] += ITS[q['rung']]
        for l in sorted(spent, key=lambda l: spent[l] / w.get(l, 1.0)):
            m = np.where(cls == l)[0]; ids = set(m.tolist()); job = pick_(c, [r for r in R if r['id'] in ids], [q for q in C if q['id'] in ids], m.tolist(), now)
            if job: return job
        return None
    return pick_(c, R, C, list(range(n)), now)


def pick_(c, R, C, ids, now):
    done = {(r['id'], r['rung']) for r in R}; busy = {(q['id'], q['rung']) for q in C if (q['id'], q['rung']) not in done and now - q['t'] < q['limit']}; job = None
    for k in range(len(ITS) - 2, -1, -1):
        S = sorted([r for r in R if r['rung'] == k and np.isfinite(r['score'])], key=lambda r: r['score'])
        for r in S[:int(len(S) / ETA)]:
            if (r['id'], k + 1) not in done and (r['id'], k + 1) not in busy: job = (r['id'], k + 1); break
        if job: break
    if job is None:
        used = {q['id'] for q in C if (q['id'], 0) in done or (q['id'], 0) in busy}; free = [i for i in ids if i not in used]
        if free: job = (free[0], 0)
        else:                                                                  # no new design left: best waiting design of the highest rung with waiting designs
            for k in range(len(ITS) - 2, -1, -1):
                S = sorted([r for r in R if r['rung'] == k and np.isfinite(r['score']) and (r['id'], k + 1) not in done and (r['id'], k + 1) not in busy], key=lambda r: r['score'])
                if S: job = (S[0]['id'], k + 1); break
    if job:
        with open(c, 'a') as f: f.write(json.dumps(dict(id=job[0], rung=job[1], t=now, pid=os.getpid(), limit=600 + 3.0 * ITS[job[1]])) + '\n')
    return job


def main():
    out, hours = sys.argv[1], float(sys.argv[2]); os.makedirs(out, exist_ok=True); lock = open(out + '/lock', 'w'); pf = out + '/pool.npz'
    fcntl.flock(lock, fcntl.LOCK_EX)
    if not os.path.exists(pf) and sys.argv[3].startswith('pool:'): z = np.load(sys.argv[3][5:]); np.savez(pf, **z)
    if not os.path.exists(pf):
        X, F, S = [], [], []
        for f in sys.argv[3:]:
            if f.endswith('.npz'): z = np.load(f, allow_pickle=True); o = np.argsort(z['F'])[:NMAX]; X += list(z['x'][o]); F += list(z['F'][o]); S += ['%s:%d' % (f, i) for i in o]
            elif f.endswith('.npy'): X.append(np.load(f)); F.append(-99.0); S.append(f + ':0')
            else: a = json.load(open(f)); u = np.array(a['currents']); X.append(np.r_[np.array(a['coils']).ravel(), u[1:] / u[0]]); F.append(-99.0); S.append(f + ':0')
        o = np.argsort(F, kind='stable'); np.savez(pf + '.tmp.npz', x=np.array(X)[o], F=np.array(F)[o], src=np.array(S)[o]); os.replace(pf + '.tmp.npz', pf)
    fcntl.flock(lock, fcntl.LOCK_UN); z = np.load(pf); X, F, src = z['x'], z['F'], z['src']; cls = z['cls'] if 'cls' in z.files else None
    import polish7 as p7, record, coilbase as cb, jax.numpy as jnp; P, Q = p7.Polisher(poly=False), p7.Polisher(poly=True); E0 = np.asarray(P.E.B0); tend = time.time() + 3600 * hours; print('start', time.strftime('%H:%M:%S', time.gmtime()), len(X), 'designs', flush=True)
    while time.time() < tend and not os.path.exists(out + '/STOP'):
        fcntl.flock(lock, fcntl.LOCK_EX); job = pick(out, len(X), cls); fcntl.flock(lock, fcntl.LOCK_UN)
        if job is None: time.sleep(20); continue
        i, k = job; f = '%s/d_%d.npz' % (out, i); t0 = time.time(); st = None; H = []; x = X[i]; row = dict(id=i, rung=k, src=str(src[i]), F=float(F[i]))
        if k and os.path.exists(f): q = np.load(f); x = q['x']; st = (float(q['mu']), q['nu']); H = q['hist'].tolist()
        n0 = len(H)
        if k == 0: x, row['prep'] = prep(x)
        try:
            while len(H) < n0 + ITS[k]:
                x, J, vio, mult, ex, h = P.run(x, verbose=0, maxit=min(60, n0 + ITS[k] - len(H)), state=st, tol=1e-7); st = (max(P.state[0], 1e-3) if P.state[0] < 1e3 else 1.0, P.state[1], P.state[2]); H += [[a[1], a[2]] for a in h[1:]]
                if len(h) < 5: break                                            # converged or no acceptable step
            V = np.log([a[0] for a in H]) + 2 * np.array([a[1] for a in H]); m = n0 + (len(H) - n0) // 2; gain = float(V[-1] - V[min(m, len(V) - 1)]); row.update(J=float(J), viol=float(vio.max()), its=len(H), gain=gain, score=float(V[-1] + min(gain, 0)))
            d = np.einsum('iak,qk->iqa', (x - X[i])[:396].reshape(4, 3, 33), E0); row['moved'] = float(1e3 * np.sqrt((d ** 2).sum(-1).mean())); sv = dict(x=x, mu=st[0], nu=st[1], hist=np.array(H))
            if k >= EX:
                y, *_ = Q.run(x, verbose=0, maxit=40, tol=1e-7); y, Je, ok = Q.restore(y, verbose=0); row.update(Je=float(Je), ok=bool(ok)); sv.update(xe=y, Je=Je)
            np.savez(f + '.tmp.npz', **sv); os.replace(f + '.tmp.npz', f)
        except Exception as e: row.update(J=9.0, score=float('inf'), error=repr(e)[:200])
        row['t'] = round(time.time() - t0, 1); row['time'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()); fcntl.flock(lock, fcntl.LOCK_EX)
        with open(out + '/rows.jsonl', 'a') as g: g.write(json.dumps(row) + '\n')
        fcntl.flock(lock, fcntl.LOCK_UN); msg = ''
        if row.get('ok') and not os.path.exists(out + '/HOLD'):
            with open('runs/register.lock', 'w') as lk:
                fcntl.flock(lk, fcntl.LOCK_EX); b = record.best_so_far()
                if 1.01 * row['Je'] < b['Q'] * (1 - 1e-4): g = '%s/coils_%d_%d.json' % (out, i, k); cb.save_coils(g, y[:396].reshape(4, 3, 33), np.r_[1.0, y[396:]]); msg = record.register(g, 'race7:%s:%d:%d' % (out, i, k), 'code/race7.py %s' % ' '.join(sys.argv[1:]), 'long descent (polish7) of design %d (%s), %d iterations' % (i, src[i], len(H)))
        print(time.strftime('%H:%M:%S', time.gmtime()), 'design %d rung %d F %.3f -> J %.5e (exact %.5e) score %.4f gain %.4f moved %.0f mm  %d its %.0fs %s %s' % (i, k, F[i], row['J'], row.get('Je', 0), row['score'], row.get('gain', 0), row.get('moved', 0), len(H), row['t'], row.get('error', ''), msg), flush=True)


if __name__ == '__main__': main()
