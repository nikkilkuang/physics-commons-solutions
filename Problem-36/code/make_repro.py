"""collect the evidence for the current best design in repro/: start design of the last polishing run, polishing records, lineage back to a random start (as far as recorded).
A design may have gone through several stages (exact polishing, even parametrisation, high-fidelity search or file, search runs); trace() follows them all.  usage: make_repro.py"""
import json, os, glob, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, lineage
W = '/workspace/'
C = [json.loads(l) for l in open(W + 'candidates.jsonl')]
POL = [dict(r, file=os.path.relpath(f, W)) for f in sorted(glob.glob(W + 'runs/pol_*/results.jsonl')) for r in map(json.loads, open(f))]
FILES = {}
for f in sorted(glob.glob(W + 'analysis/*.json')):
    try: o = json.load(open(f))
    except Exception: continue
    if isinstance(o, list) and o and isinstance(o[0], dict) and 'x' in o[0] and 'src' in o[0]:
        for a in o: FILES[(a['src'], a['counter'])] = (os.path.relpath(f, W), a)


def polished(src, counter):
    r = [r for r in POL if r['key'] == [src, counter]]; r.sort(key=lambda r: r['J']); return r


def trace(src, counter, before=None):
    """list of steps, newest first; every step has a text and, if known, the coefficients x the step STARTED from or produced"""
    out = []
    while True:
        P = [r for r in polished(src, counter)]
        if P and not (out and out[-1].get('kind') == 'polish' and out[-1]['key'] == [src, counter]):
            for r in P: out.append(dict(kind='polish', key=r['key'], text='exact polishing: J %.5e, %d iterations, converged %s (%s)' % (r['J'], r['nit'], r['conv'], r['file']), x=r['x']))
        if (src, counter) in FILES: f, a = FILES[(src, counter)]; out.append(dict(kind='start', text='start design of the polishing: %s' % f, x=a['x']))
        if src.startswith('repar:'):                                          # repar:<candidate>:<alphas>
            _, name, al = src.split(':', 2); c = [c for c in C if name in c['file']][0]; out.append(dict(kind='repar', text='even parametrisation of the coils (code/repar.py, alpha %s) of %s, Q %.5e' % (al, name, c['Q']))); src, counter = c['seed'].rsplit(':', 1); counter = int(counter); continue
        if src.startswith('repar'): al, src = src[5:].split(':', 1); out.append(dict(kind='repar', text='even parametrisation of the small coils (code/repar.py, alpha %s)' % al)); continue
        if src == 'submission/coils.json': c = [c for c in C if c['seed'] != 'submission/coils.json:0'][-1] if before is None else before; c = sorted([d for d in C if d['time'] < '2026-12-31T13:57' and d['valid']], key=lambda d: d['Q'])[0]; out.append(dict(kind='file', text='registered design of %s, Q %.5e' % (c['time'], c['Q']))); src, counter = c['seed'].rsplit(':', 1); counter = int(counter); continue
        if src.endswith('.npz'):
            z = np.load(W + src)
            if 'src' in z: f, i = json.loads(str(z['src']))[counter]; f = os.path.relpath(os.path.normpath(os.path.join(W + 'code', f)) if f.startswith('..') else os.path.join(W, f), W); m = json.loads(str(np.load(W + f)['meta']))[i]; out.append(dict(kind='hifi', text='re-optimised with the fine engine (code/hifi.py): %s #%d, F %.3f, from %s entry %d, F %.3f' % (src, counter, float(z['F'][counter]), f, i, m['F']), x=np.asarray(z['x'][counter]).tolist()))
            else: m = json.loads(str(z['meta']))[counter]
            src, counter = m['src'], m['counter']; continue
        if src.startswith('runs/'):
            L = lineage.chain(src, counter); nxt = None
            for q in L:
                if q.get('missing'): break
                out.append(dict(kind='search', text='%-18s #%-8s %-9s %-12s F %.3f  parents %s' % (q['src'], q['counter'], q.get('op'), str(q.get('fam'))[:12], q['F'], [tuple(p) if isinstance(p, list) else p for p in (q.get('par') or [])][:2]), x=q.get('x')))
            if L[-1].get('missing') and (str(L[-1]['src']).startswith('repar') or str(L[-1]['src']).endswith('.npz') or str(L[-1]['src']).startswith('analysis')): src, counter = L[-1]['src'], L[-1]['counter']; continue
            return out, not (L[-1].get('missing') or L[-1].get('open'))
        return out, False


def main():
    b = min((c for c in C if c['valid']), key=lambda c: c['Q']); src, counter = b['seed'].rsplit(':', 1); counter = int(counter); os.makedirs(W + 'repro', exist_ok=True); S, comp = trace(src, counter)
    pol = polished(src, counter); json.dump(pol, open(W + 'repro/polish_record.json', 'w')); start = next((s for s in S if s['kind'] not in ('polish', 'repar') and s.get('x')), None)
    if S[0]['kind'] == 'polish' and len(S) > 1 and S[1]['kind'] == 'repar' and not src.startswith('repar:'):          # the polishing started from an evenly parametrised copy of the next design with coefficients
        import repar; al = float(src[5:].split(':')[0]); base = next(s for s in S[1:] if s.get('x')); start = dict(x=repar.even(np.array(base['x']), al)[0].tolist(), text='even parametrisation, alpha %s, of: %s' % (al, base['text']))
    assert start, 'start design of the polishing run not found'; json.dump([dict(x=start['x'], F=0.0, src=src, counter=counter, origin=start['text'])], open(W + 'repro/start_design.json', 'w')); json.dump(S, open(W + 'repro/lineage.json', 'w'))
    with open(W + 'repro/lineage.txt', 'w') as g:
        g.write('Lineage of %s (Q = %.6e), newest first; F = log J + 2 x violation at exploration fidelity\n%s\n' % (b['file'], b['Q'], 'complete back to a random start' if comp else 'the oldest entries lie in the first program versions, which recorded the parents only partly; the chain is therefore incomplete before the last line'))
        for s in S: g.write(s['text'] + '\n')
    print(open(W + 'repro/lineage.txt').read())


if __name__ == '__main__': main()
