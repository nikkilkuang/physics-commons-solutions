"""exact finishing of the best designs of the batched searches (deep.py is a screening tool: about 1e-4 accurate in J, smooth contacts).
usage: CUDA_VISIBLE_DEVICES=g python finish.py OUT HOURS DIR...        DIR: directories of deephop.py or deepsearch.py; read again and again
Every design whose screened value log J lies below (log of the best exactly finished J) + MARGIN is polished with polish7.py: smooth contacts until convergence, then the polygons of check.py, then restored to
strict feasibility; a new best is registered (check.py) by record.py.  Files: OUT/rows.jsonl, OUT/p_<k>.npz (start xs, smooth end x, exact end xe, history)."""
import os, sys, json, time, glob, fcntl
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '1')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
MARGIN = float(os.environ.get('MARGIN', '6e-4')); CFG = dict(NS=int(os.environ.get('NS', '400')), GAIN=float(os.environ.get('GAIN', '2e-5')), TOL=float(os.environ.get('TOL', '1e-7')), NP=int(os.environ.get('NP', '60')))          # stop rules of the exact finishing; stored with every result
ONLY = os.environ.get('ONLY', '').split(',') if os.environ.get('ONLY') else None                                                       # ONLY=tag,tag: finish these designs only


def gather(dirs):
    """(tag, screened phi, x, description) of all finished designs"""
    L = []
    for d in dirs:
        for f in sorted(glob.glob(d + '/min_*.npz')):
            r = f.split('min_')[-1][:-4]
            try: z = np.load(f); R = [json.loads(l) for l in open(f[:-4] + '.jsonl')]
            except Exception: continue
            for k in range(min(len(R), len(z['x']))):
                if R[k].get('viol', 0) < 3e-3: L.append(('%s:%s:%d' % (d, r, k), float(z['phi'][k]), z['x'][k], 'child of %s (%s %s %s), rng %s' % (R[k]['a'], R[k]['kind'], R[k]['b'], R[k]['amp'], R[k]['seed'])))
        if glob.glob(d + '/res_*.jsonl'):
            import deepstat
            try: R, X = deepstat.load(d)
            except Exception: continue
            L += [('%s:%d' % (d, r['id']), r['phi'], x, 'descent of %s, %d iterations' % (r['src'], r['its'])) for r, x in zip(R, X)]
    return L


def smooth(P, xs, best=None):
    """polish7 with smooth contacts until convergence; stops early when the design cannot reach the value best"""
    x = np.array(xs); st = None; H = []
    while len(H) < CFG['NS']:
        x, J, vio, mult, ex, h = P.run(x, verbose=0, maxit=50, state=st, tol=CFG['TOL']); st = (max(P.state[0], 1e-3) if P.state[0] < 1e3 else 1.0, P.state[1], P.state[2]); H += [[a[1], a[2]] for a in h[1:]]
        if len(h) < 5 or (len(H) >= 100 and np.log(H[-50][0] / H[-1][0]) < CFG['GAIN']): break
        if best and len(H) >= 100 and np.log(J) > np.log(best) + 1.5e-3: break
    return x, J, vio, H


def polygons(Q, x):
    """the same with the polygon distances of check.py, then restored to strict feasibility"""
    y, *_ = Q.run(x, verbose=0, maxit=CFG['NP'], tol=CFG['TOL']); return Q.restore(y, verbose=0)


def main():
    out, hours, dirs = sys.argv[1], float(sys.argv[2]), sys.argv[3:]; os.makedirs(out, exist_ok=True); import polish7 as p7, record, coilbase as cb; P, Q = p7.Polisher(poly=False), p7.Polisher(poly=True); tend = time.time() + 3600 * hours; lf = out + '/rows.jsonl'; lock = open(out + '/lock', 'w')
    while time.time() < tend and not os.path.exists(out + '/STOP'):
        fcntl.flock(lock, fcntl.LOCK_EX); rows = [json.loads(l) for l in open(lf)] if os.path.exists(lf) else []; c = out + '/claims.jsonl'; cl = {json.loads(l)['tag'] for l in open(c)} if os.path.exists(c) else set(); best = min([r['Je'] for r in rows if r.get('ok')] + [record.best_so_far()['Q'] / 1.01]); L = [l for l in gather(dirs) if l[0] not in cl and l[1] < np.log(best) + MARGIN and (ONLY is None or l[0] in ONLY)]; L.sort(key=lambda l: l[1])
        if L:
            with open(c, 'a') as f: f.write(json.dumps(dict(tag=L[0][0], t=time.time(), pid=os.getpid())) + '\n')
        k = len(cl); fcntl.flock(lock, fcntl.LOCK_UN)
        if not L and ONLY: break
        if not L: time.sleep(20); continue
        tag, phi, xs, desc = L[0]; t0 = time.time(); H = []; row = dict(tag=tag, phi=phi, k=k, desc=desc); msg = ''
        try:
            x, J, vio, H = smooth(P, xs, best)
            row.update(J=float(J), viol=float(vio.max()), its=len(H))
            if MARGIN > 1e-3 and np.log(J) > np.log(best) + 2e-4: y, Je, ok = x, J, False          # wide margin: only designs that are really better get the exact last stage
            else: y, Je, ok = polygons(Q, x)
            row.update(Je=float(Je), ok=bool(ok)); np.savez('%s/p_%d.npz' % (out, k), xs=xs, x=x, xe=y, J=J, Je=Je, hist=np.array(H), tag=tag, cfg=json.dumps(CFG))
        except Exception as e: row['error'] = repr(e)[:300]
        row.update(t=round(time.time() - t0, 1), time=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())); fcntl.flock(lock, fcntl.LOCK_EX)
        with open(lf, 'a') as f: f.write(json.dumps(row) + '\n')
        fcntl.flock(lock, fcntl.LOCK_UN)
        if row.get('ok') and not os.path.exists(out + '/HOLD'):
            with open('runs/register.lock', 'w') as lk:
                fcntl.flock(lk, fcntl.LOCK_EX); b = record.best_so_far()
                if 1.01 * row['Je'] < b['Q'] * (1 - 1e-5): g = '%s/coils_%d.json' % (out, k); cb.save_coils(g, y[:396].reshape(4, 3, 33), np.r_[1.0, y[396:]]); msg = record.register(g, 'finish:%s:%d<%s' % (out, k, tag), 'code/finish.py %s' % ' '.join(sys.argv[1:]), 'exact finishing (polish7, %d smooth iterations) of %s: %s' % (len(H), tag, desc))
        print(time.strftime('%H:%M:%S', time.gmtime()), tag, 'phi %.5f -> J %.6e exact %.6e ok %s its %d %.0fs %s %s' % (phi, row.get('J', 0), row.get('Je', 0), row.get('ok'), row.get('its', 0), row['t'], row.get('error', ''), msg), flush=True)


if __name__ == '__main__': main()
