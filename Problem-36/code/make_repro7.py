"""evidence for the current best in repro/: lineage.txt, lineage.json (all recorded ancestors with coefficients), last_stage.json (start of the exact finishing), deep_stage.json (start of the batched descent before it)
usage: make_repro7.py"""
import os, sys, json
W = '/workspace/'; sys.path.insert(0, W + 'code'); os.chdir(W)
import numpy as np, lineage7
C = [json.loads(l) for l in open('candidates.jsonl')]; b = min((c for c in C if c['valid']), key=lambda c: c['Q']); S, full = lineage7.trace(b['seed']); L = lambda v: np.asarray(v, float).tolist(); os.makedirs('repro', exist_ok=True)
json.dump([{k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in s.items()} for s in S], open('repro/lineage.json', 'w')); f = S[0]; assert f['step'] in ('finish', 'race7'), f['step']
json.dump(dict(file=b['file'], Q=b['Q'], seed=b['seed'], step=f['step'], J=f['J'], cfg=f.get('cfg'), x0=L(f['x0'])), open('repro/last_stage.json', 'w')); d = next((s for s in S[1:] if s['step'] in ('deephop', 'deepsearch', 'ramp')), None)
if d: json.dump(dict(tag=d['tag'], step=d['step'], text=d['text'], J=d['J'], x0=L(d['x0']), x=L(d['x']), its=int(d.get('its') or [int(w) for w in d['text'].replace(',', ' ').split() if w.isdigit()][-1])), open('repro/deep_stage.json', 'w'))
with open('repro/lineage.txt', 'w') as g:
    g.write('Lineage of %s (Q = %.6e), newest step first.  F = log J + 2 x violation at exploration fidelity\n%s\n' % (b['file'], b['Q'], 'complete back to a random start design' if full else 'the oldest entries lie in the first program versions, which recorded the parents only partly; the chain is incomplete before the last line')); g.write(''.join(s['text'] + '\n' for s in S))
print(open('repro/lineage.txt').read()); print('steps', [s['step'] for s in S][:8])
