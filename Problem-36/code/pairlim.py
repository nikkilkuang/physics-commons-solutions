"""deep.py with a coil-coil limit of its own for every pair of coils (off[pair] is added to the limit; -1 = no limit for this pair).  The validated file deep.py is not changed: its source is loaded with five insertions.
test:  pairlim.py OUT.npz N    price of the single contacts: the best designs are continued with the limit switched off for some pairs only"""
import os, sys, types
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
S = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'deep.py')).read(); n0 = 0
for a, b, k in (("(n['sag'][PI] + n['sag'][PJ] + g_)[:, None]", "(n['sag'][PI] + n['sag'][PJ] + g_ + self.off)[:, None]", 1), ("(n['sag'][PI[ip]] + n['sag'][PJ[ip]] + g_)", "(n['sag'][PI[ip]] + n['sag'][PJ[ip]] + g_ + self.off[ip])", 1),
                ("(n['sag'][PI[o['ip']]] + n['sag'][PJ[o['ip']]] + g_)", "(n['sag'][PI[o['ip']]] + n['sag'][PJ[o['ip']]] + g_ + self.off[o['ip']])", 1), ("cC = l['cc'] + n['sag'][i] + n['sag'][j] + g_ - d", "cC = l['cc'] + n['sag'][i] + n['sag'][j] + g_ + self.off[s['ip']] - d", 1), ("cC = l['cc'] + n['sag'][i] + n['sag'][j] + g_ - F", "cC = l['cc'] + n['sag'][i] + n['sag'][j] + g_ + self.off[ip] - F", 1)):
    assert S.count(a) == k, (a, S.count(a)); S = S.replace(a, b)
D = types.ModuleType('deep_pair'); D.__file__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'deep.py'); sys.modules['deep_pair'] = D; exec(compile(S.split("\nif __name__ == '__main__':")[0], 'deep_pair', 'exec'), D.__dict__)
PAIRS = [(int(i), int(j), int(g)) for i, j, g in zip(D.PI, D.PJ, D.PG)]


def engine(off, **k):
    """off: dict (i, j, G) -> additional distance; 'all': value for all pairs"""
    o = np.array([off.get(p, off.get((p[1], p[0], p[2]), off.get('all', 0.0))) for p in PAIRS]); cls = type('Pair', (D.Deep,), dict(off=D.jnp.asarray(o))); return cls(**k)


if __name__ == '__main__':
    import time, deepstat; out, n = sys.argv[1], int(sys.argv[2]); R, X = deepstat.load('runs/deep_d'); o = np.argsort([r['phi'] for r in R]); o = [i for i in o if R[i]['viol'] < 1e-3][:n]; X = np.array([X[i] for i in o]); print('pairs', PAIRS); print('start', np.round([R[i]['phi'] for i in o], 4)); res = {}
    tw, gs = {(1, 3, 0): -1.0}, {(0, 0, 2): -1.0}
    for name, off in (('none off', {}), ('twins off', tw), ('crossing (0,0,2) off', gs), ('both off', {**tw, **gs}), ('all but these off', {'all': -1.0, (1, 3, 0): 0.0, (0, 0, 2): 0.0}), ('all off', {'all': -1.0})):
        t = time.time(); E = engine(off); Z = E.init(X)
        for k in range(8): Z, H = E.run(Z, 100)
        p = np.asarray(H['phi'][-1]); res[name] = p; print('%-24s best %.4f  J %.4e  all %s  %.0f s' % (name, p.min(), float(np.asarray(Z['J'])[p.argmin()]), np.round(np.sort(p)[:8], 3), time.time() - t), flush=True); res['x ' + name] = np.asarray(Z['x'])
    np.savez(out, **{k.replace(' ', '_'): v for k, v in res.items()})
