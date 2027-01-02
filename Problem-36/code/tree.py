"""The complete ancestry of the submitted design: the main line of chain.py and all designs that gave a coil or a section to one of its members (donors), with their own ancestors, back to the random start designs.
usage: python tree.py build                                  collects the records from runs/ -> repro/tree.json, repro/tree.npz, repro/tree.txt
       python tree.py starts                                 CPU: makes the start design of every descent of deep.py again from its parent, donor and seed and compares it with the recorded one
       CUDA_VISIBLE_DEVICES=g python tree.py links OUT       GPU, a few minutes: repeats all descents of deep.py from their start designs in one batch and compares the results with the records
The steps of the staged search (Levenberg-Marquardt) are repeated by chain.py for the main line only; for the donors their records are listed."""
import os, sys, json, time
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '2')
MODE = sys.argv[1] if len(sys.argv) > 1 else ''
if MODE != 'links': os.environ['JAX_PLATFORMS'] = 'cpu'
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; sys.path.insert(0, W + 'code'); os.chdir(W)
import numpy as np, chain
FJ, FX, FT = W + 'repro/tree.json', W + 'repro/tree.npz', W + 'repro/tree.txt'


def build():
    import lineage7; npz, jl = lineage7.npz, lineage7.jl; C = [json.loads(l) for l in open('candidates.jsonl')]; c = min((c for c in C if c['valid']), key=lambda c: c['Q']); N, A = {}, {}; todo = [c['seed'].split('<')[0]]
    name = lambda d, ref, i: str(ref['dsrc'][int(i[2:])]) if i.startswith('d:') else str(ref['src'][int(i[2:])]) if i.startswith('i:') else '%s:%s' % (d, i); coil = lambda d, ref, i: ref['dx'][int(i[2:])] if i.startswith('d:') else ref['x'][int(i[2:])] if i.startswith('i:') else npz('%s/min_%s.npz' % (d, i.split(':')[0]))['x'][int(i.split(':')[1])]
    while todo:
        t = todo.pop()
        if t in N: continue
        q = t.split(':'); d = q[0]; put = lambda **k: A.update({'%s|%s' % (t, a): np.asarray(v) for a, v in k.items()})
        if d == 'finish': z = npz('%s/p_%s.npz' % (q[1], q[2])); N[t] = dict(step='finish', parent=str(z['tag']), donor=None, J=float(z['Je']), text='exact finishing'); put(x0=z['xs'], x=z['xe'])
        elif os.path.exists(d + '/ref.npz'):
            ref = npz(d + '/ref.npz'); m = jl('%s/min_%s.jsonl' % (d, q[1]))[int(q[2])]; z = npz('%s/min_%s.npz' % (d, q[1])); i = int(q[2]); b = m['b']; N[t] = dict(step='hop', parent=name(d, ref, m['a']), donor=name(d, ref, b) if b else None, seed=m['seed'], kind=m['kind'], own_donor=b, ndonors=len(ref['dx']), info=m['info'], amp=m['amp'], its=m['its'], J=m['J'], phi=m['phi'], time=m['time'], text='changed copy (%s %s, rng %s), descent of %d iterations' % (m['kind'], m['info'], m['seed'], m['its']))
            put(x0=z['x0'][i], x=z['x'][i], par=coil(d, ref, m['a']), **(dict(don=coil(d, ref, b)) if b else {}))
        elif len(q) == 3 and q[1][0] == 'g': r, k = int(q[1][1:]), int(q[2]); g = jl('%s/gmin_%d.jsonl' % (d, r))[k]; p = npz(d + '/pool.npz'); i = int(g['job'][1:]); N[t] = dict(step='ghost', parent=str(p['src'][i]), donor=None, its=g['its'], J=g['J'], phi=g['phi'], time=g['time'], text='descent without the coil-coil limit, %d iterations' % g['its']); put(x0=p['x'][i], x=npz('%s/gmin_%d.npz' % (d, r))['x'][k])
        elif len(q) == 3: m = jl('%s/min_%s.jsonl' % (d, q[1]))[int(q[2])]; r, k = (int(v) for v in m['a'][1:].split(':')); first = chain.first_pass(d, r, k, m['n']); N[t] = dict(step='ramp', parent='%s:%s' % (d, m['a']), donor=None, seed=[r, k], variant=int(m['n'].split(':')[1]), version='first' if first else 'exact', info=m['info'], its=m['its'], J=m['J'], phi=m['phi'], time=m['time'], text='slow closing of the coil-coil limit (%s%s), %d iterations' % (m['info'], ', program version a5ca15c' if first else '', m['its'])); put(x=npz('%s/min_%s.npz' % (d, q[1]))['x'][int(q[2])])
        else:
            import lineage; L = lineage.chain(d, int(q[1])); s = L[0]; assert not s.get('missing'); par = ['%s:%s' % (L[1]['src'], L[1]['counter'])] if len(L) > 1 else []
            N[t] = dict(step='search' if par else 'random start', parent=par[0] if par else None, donor=None, F=s['F'], op=s.get('op'), fam=s.get('fam'), text=('random start design of the type %s' % s.get('fam') if not par else 'changed copy (%s)' % s.get('op')) + ', descent of the staged search'); put(x=np.array(s['x']))
        todo += [v for v in (N[t]['parent'], N[t]['donor']) if v]
    dep = {}; f = lambda t: dep.setdefault(t, 1 + max([f(v) for v in (N[t]['parent'], N[t]['donor']) if v] + [0])); o = sorted(N, key=lambda t: (f(t), t)); main = [c['seed'].split('<')[0]]
    while N[main[-1]]['parent']: main.append(N[main[-1]]['parent'])
    for t in N: N[t].update(level=f(t), main=t in main)
    json.dump(dict(candidate=c['file'], sha256=c['sha256'], Q=c['Q'], nodes={t: N[t] for t in o}), open(FJ, 'w'), indent=1); np.savez(FX, **A); nr = [t for t in o if not N[t]['parent']]
    with open(FT, 'w') as g:
        g.write('Complete ancestry of %s (Q = %.6e): %d designs, %d of them random start designs; * = main line (repro/lineage.txt)\nlevel, design, value (J at the full limits or without the coil-coil limit; F = log J + 2 x violation in the staged search), parent, donor of a coil or section, step\n' % (c['file'], c['Q'], len(N), len(nr)))
        for t in o: n = N[t]; g.write('%2d %s %-24s %-15s parent %-22s donor %-18s %s\n' % (n['level'], '*' if n['main'] else ' ', t.replace('runs/', ''), 'J %.4e' % n['J'] if 'J' in n else 'F %.3f' % n['F'], (n['parent'] or '-').replace('runs/', ''), (n['donor'] or '-').replace('runs/', ''), n['text']))
    print(open(FT).read())


def load(): a = json.load(open(FJ)); z = np.load(FX); return a['nodes'], {k: z[k] for k in z.files}, a


if __name__ == '__main__':
    if MODE == 'build': build(); sys.exit()
    N, A, a = load(); import gen, deepgen as dg; deep_ = [t for t in N if N[t]['step'] in ('ghost', 'ramp', 'hop')]; t0 = time.time(); bad = 0; first = next(t for t in N if N[t]['main'] and N[t]['step'] == 'ramp'); dev = lambda u, v: float(np.abs(np.asarray(u) - np.asarray(v)).max())
    frame = lambda x: dg.join(*gen.align(*dg.split(A[first + '|x']), *dg.split(x))[:2])                                    # order of the coils, symmetry images and start of the parameter in the lists of the hop search (deephop_init.py)
    def start(t):
        n = N[t]; X = lambda k: A[k + '|x']
        if n['step'] == 'ghost': return X(n['parent']), {}
        if n['step'] == 'ramp': return chain.start_ramp(n, X(n['parent']))
        p, d = (X(v) if v and v.split(':')[0] == t.split(':')[0] else frame(X(v)) if v else None for v in (n['parent'], n['donor'])); return chain.start_hop(dict(n, donor=n['own_donor']), p, d)
    if MODE == 'starts':
        for t in deep_:
            x, i = start(t); r = A.get(t + '|x0'); e = dev(x, r) if r is not None else None; ok = (e is None or e == 0.0) and i.get('info', N[t].get('info')) == N[t].get('info'); bad += not ok; print('  %-6s %-20s %s %s' % (N[t]['step'], t, 'start design not recorded, same parameters' if e is None and ok else 'difference %s' % e, '' if ok else '  <-- FAIL'), flush=True)
        print('starts of the whole tree: %s, %d descents, %.0f s' % ('PASS' if not bad else '%d FAILURES' % bad, len(deep_), time.time() - t0)); sys.exit(bad > 0)
    out = sys.argv[2]; os.makedirs(out, exist_ok=True); R = chain.Batch().run([(start(t)[0], N[t]['step'], N[t]['its']) for t in deep_]); rep = []
    for t, r in zip(deep_, R):
        x = frame(r[0]) if N[t]['step'] == 'hop' else r[0]; e = dev(x, A[t + '|x']); rep.append(dict(tag=t, step=N[t]['step'], J=r[1], J_recorded=N[t]['J'], largest_difference=e)); print('  %-6s %-20s J %.9e recorded %.9e  largest difference of a coefficient %.1e' % (N[t]['step'], t, r[1], N[t]['J'], e), flush=True)
    same = sum(q['J'] == q['J_recorded'] and q['largest_difference'] == 0 for q in rep); json.dump(dict(sha256=a['sha256'], designs=len(N), random_starts=sum(not n['parent'] for n in N.values()), descents=len(rep), identical=same, seconds=time.time() - t0, rows=rep), open(out + '/report_tree.json', 'w'), indent=1); print('%d of %d descents agree with the records in every bit, %.0f s' % (same, len(rep), time.time() - t0))
