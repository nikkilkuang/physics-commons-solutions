"""ancestry of a registered design through the batched descents: lineage7.py [CANDIDATE-DIR] [OUT.json]
Follows the first parent: finish.py <- deephop.py (children of known minima) <- deepsearch.py (descents) <- pools <- archive of the staged search (runs/*/shard_*.npz, via lineage.py) <- random start.
Every step: text, J or F, coefficients x of its result and, where stored, x0 of its start.  The donors of exchanged sections are followed as side branches (only named, not resolved)."""
import os, sys, json, glob
W = '/workspace/'; sys.path.insert(0, W + 'code'); os.chdir(W)
import numpy as np, lineage
_m = {}


def npz(f):
    if f not in _m: z = np.load(f, allow_pickle=True); _m[f] = {k: z[k] for k in z.files}
    return _m[f]


def jl(f):
    if f not in _m: _m[f] = [json.loads(l) for l in open(f)]
    return _m[f]


def find(x, runs='runs/*'):
    """(run, counter, row) of the archived design with exactly these coefficients (the re-parametrisation of race7.prep changes only coils that are too fast)"""
    best = None
    for f in sorted(glob.glob(runs + '/shard_*.npz')):
        try: z = np.load(f); X = z['x']
        except Exception: continue
        d = np.abs(X[:, :396].reshape(-1, 4, 99) - x[:396].reshape(4, 99)).max(2); k = int(d.min(1).argmin()); n = int((d[k] < 1e-12).sum())
        if n and (best is None or n > best[0]): best = (n, os.path.dirname(f), json.loads(str(z['rows']))[k])
        if best and best[0] == 4: break
    return best


def trace(tag):
    out = []
    while True:
        tag = str(tag).split('<')[0]
        if tag.startswith('finish:'): d, k = tag[7:].rsplit(':', 1); z = npz('%s/p_%s.npz' % (d, k)); out.append(dict(step='finish', tag=tag, text='exact finishing (polish7.py): %d smooth iterations to J %.6e, then the polygons of check.py: J %.6e' % (len(z['hist']), z['J'], z['Je']), J=float(z['Je']), x0=z['xs'], x=z['xe'], xsmooth=z['x'], cfg=json.loads(str(z['cfg'])) if 'cfg' in z else None)); tag = str(z['tag']); continue
        if tag.startswith('race7:'): d, i, r = tag[6:].rsplit(':', 2); z = npz('%s/d_%s.npz' % (d, i)); p = npz(d + '/pool.npz'); out.append(dict(step='race7', tag=tag, text='long descent (polish7.py), %d iterations: J %.6e, exact %.6e' % (len(z['hist']), z['hist'][-1][0], z['Je']), J=float(z['Je']), x0=p['x'][int(i)], x=z['xe'])); tag = str(p['src'][int(i)]); continue
        if tag.startswith('race_b:'): i = tag.split(':')[1]; z = npz('runs/race_b/d_%s.npz' % i); p = npz('runs/race_b/pool.npz'); out.append(dict(step='race7', tag=tag, text='long descent (polish7.py), %d iterations: J %.6e' % (len(z['hist']), z['hist'][-1][0]), J=float(z['hist'][-1][0]), x0=p['x'][int(i)], x=z['x'])); tag = str(p['src'][int(i)]); continue
        if tag.startswith('hop_'): tag = 'runs/' + tag; continue
        if tag.startswith('reconnection (') and ' of ' in tag: a, b = tag.split(' of ', 1); out.append(dict(step='recon', tag=tag, text='a strand of one coil was cut and rejoined with its mirror image (reconnect.py, recon_closed.py): %s' % a)); tag = b; continue
        q = tag.split(':')
        if tag.startswith('runs/') and len(q) == 3 and os.path.exists('%s/gmin_%s.npz' % (q[0], q[1])):
            d, r, k = q; m = jl('%s/min_%s.jsonl' % (d, r))[int(k)]; z = npz('%s/min_%s.npz' % (d, r)); gr, gk = (int(v) for v in m['a'][1:].split(':')); g = jl('%s/gmin_%d.jsonl' % (d, gr))[gk]; y = npz('%s/gmin_%d.npz' % (d, gr)); import ghostramp, chain; old = chain.first_pass(d, gr, gk, m['n']); V, ks = (chain.variants_first if old else ghostramp.variants)(np.asarray(y['x'][gk]), np.random.default_rng([gr, gk])); v = int(m['n'].split(':')[1])
            out.append(dict(step='ramp', tag=tag, text='slow closing of the coil-coil limit (ghostramp.py) from ghost minimum %s, crossings led past each other on the other side: %s of %s%s; %d iterations: log J %.5f' % (m['a'], list(V[v][0]), ks, ' (changed with gen.flip, program version a5ca15c)' if old else '', m['its'], m['phi']), J=m['J'], x0=V[v][1], x=z['x'][int(k)], its=m['its'])); p = npz(d + '/pool.npz'); i = int(g['job'][1:]); out.append(dict(step='ghost', tag='%s:%s' % (d, m['a']), text='descent without the coil-coil limit (ghostramp.py), %d iterations: log J %.5f, class %s' % (g['its'], g['phi'], g['cls']), J=g['J'], x0=p['x'][i], x=y['x'][gk], its=g['its'])); tag = str(g['src']); continue
        if tag.startswith('runs/') and os.path.exists(q[0] + '/ref.npz'):
            d, r, k = q; ref = npz(d + '/ref.npz')
            if r == 'i': tag = str(ref['src'][int(k)]); continue
            m = jl('%s/min_%s.jsonl' % (d, r))[int(k)]; z = npz('%s/min_%s.npz' % (d, r)); b = m['b']; bn = None
            if b: bn = str(ref['dsrc'][int(b[2:])]) if b.startswith('d:') else str(ref['src'][int(b[2:])]) if b.startswith('i:') else '%s:%s' % (d, b)
            out.append(dict(step='deephop', tag=tag, text='basin hopping (deephop.py): child of %s by %s%s, amplitude %s m, %s, rng %s; batched descent of %d iterations: log J %.5f' % (m['a'], m['kind'], ' with ' + bn if bn else '', m['amp'], m['info'], m['seed'], m['its'], m['phi']), J=m['J'], x0=z['x0'][int(k)], x=z['x'][int(k)], donor=bn)); tag = '%s:%s' % (d, m['a']); continue
        if tag.startswith('runs/') and glob.glob(q[0] + '/res_*.jsonl'):
            import deepstat
            if q[0] not in _m: _m[q[0]] = deepstat.load(q[0])
            R, X = _m[q[0]]; k = next(i for i, r in enumerate(R) if r['id'] == int(q[1])); p = npz(q[0] + '/pool.npz'); out.append(dict(step='deepsearch', tag=tag, text='batched descent (deepsearch.py) %s, %d iterations: log J %.5f' % (tag, R[k]['its'], R[k]['phi']), J=R[k]['J'], x0=p['x'][int(q[1])], x=X[k])); tag = str(p['src'][int(q[1])]); continue
        if 'known_true' in tag:
            i = int(q[-1]); z = npz('analysis/known_true.npz'); x = z['x'][i]; b = find(x); out.append(dict(step='archive', tag=tag, text='design %d of the archive analysis/known_true.npz, F %.3f' % (i, z['F'][i]), F=float(z['F'][i]), x=x))
            if not b: out.append(dict(step='unknown', text='origin not found in the shards')); return out, False
            tag = '%s:%d' % (b[1], b[2]['counter']); continue
        if tag.startswith('runs/'):
            L = lineage.chain(q[0], int(q[1])); miss = False
            for c in L:
                if c.get('missing'): out.append(dict(step='missing', tag='%s:%s' % (c['src'], c['counter']), text='NOT RECORDED: %s #%s' % (c['src'], c['counter']))); miss = True; break
                out.append(dict(step='search', tag='%s:%d' % (c['src'], c['counter']), text='%-16s #%-8d %-9s %-12s F %.3f' % (c['src'], c['counter'], c.get('op'), c.get('fam', '')[:12], c['F']), F=c['F'], x=np.array(c['x'])))
            return out, not (miss or L[-1].get('open'))
        out.append(dict(step='unknown', tag=tag, text='unknown origin ' + tag)); return out, False


if __name__ == '__main__':
    C = [json.loads(l) for l in open('candidates.jsonl')]; c = next(c for c in C if sys.argv[1].rstrip('/').split('/')[-1] in c['file']) if len(sys.argv) > 1 and sys.argv[1] != '-' else min((c for c in C if c['valid']), key=lambda c: c['Q']); print(c['file'], 'Q %.6e' % c['Q'], c['seed']); S, full = trace(c['seed'])
    for s in S: print('  ' + s['text'])
    print('complete back to a random start' if full else 'incomplete before the last line')
    if len(sys.argv) > 2: json.dump([{k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in s.items()} for s in S], open(sys.argv[2], 'w'))
