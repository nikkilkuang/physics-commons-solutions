"""Appends finished runs of the final program (final seeds, run without identification columns, ablation, learning curve) and of the matched reference to trials.jsonl, each once.   python record.py [--dry]"""
import glob, json, os, sys, time
sys.path.insert(0, '/workspace/code')
import numpy as np, pyarrow.parquet as pq
import metrics
J = os.path.join; T = '/workspace/trials.jsonl'; have = {json.loads(l)['name'] for l in open(T) if l.strip()}; new = []
check = metrics.checker(); truth = None
def note(name):          # what the settings do not show
    n = {'sixteenth': 6, 'eighth': 12, 'quarter': 24, 'half': 48}.get(name.split('_')[1]) if name.startswith('learning_') else None
    if n: return {'note': f'learning curve: only the first {n} of 96 row groups of the training file (code/subset_fit.py)'}
    if name.startswith('ablation_raw_id'): return {'note': 'identification as the probabilities of the file instead of logarithms of likelihood ratios (code/raw_id_fit.py)'}
    if name.startswith('ablation_relative_xy'): return {'note': 'track positions only relative to the leading track, as in the file (code/relative_xy_fit.py)'}
    if name.startswith('larger_'): return {'note': 'larger network, compared with the runs of the ablation (16 passes)'}
    return {}
def full(qr):
    global truth
    if truth is None: truth = check.load_truth('/data/TFlaT_validation_samples.parquet')
    m = metrics.full(qr, *truth); return {k: (round(float(v), 6) if isinstance(v, (int, float, np.floating)) else v) for k, v in m.items()}
for f in sorted(glob.glob('/workspace/runs/final/seed*/summary.json') + glob.glob('/workspace/runs/final_no_id/*/summary.json') + glob.glob('/workspace/runs/full_trials/*/summary.json') + glob.glob('/workspace/runs/ablation/*/summary.json') + glob.glob('/workspace/runs/learning/*/summary.json') + glob.glob('/workspace/runs/larger/*/summary.json')):
    d = os.path.dirname(f); kind, last = d.split('/')[-2:]; name = f'{kind}_{last}'
    if name in have or (kind == 'final' and os.path.islink(d)): continue
    s = json.load(open(f)); z = np.load(J(d, 'validation_logit.npy')); c = s['config']
    hist = [dict(zip(h, map(float, v))) for h, *rows in [[l.strip().split(',') for l in open(J(d, 'curves.csv'))]] for v in rows]
    new.append({'time': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(os.path.getmtime(f))), 'name': name, 'seed': s['seed'], 'program': 'final', 'settings': c, 'validation': full(np.tanh(z * s['k'] / 2)), 'k': s['k'], 'history': hist, 'parameters': s['parameters'],
                'training_events_processed': s['training_events_processed'], 'lost_events_at_most': s['of_these_lost_in_interruptions_at_most'], 'wall_seconds': s['wall_seconds'], 'peak_gpu_memory_gb': s['peak_gpu_memory_gb'], **note(name)})
for f in sorted(glob.glob('/workspace/runs/reference_out/predictions_seed*.parquet')):
    k = int(f.split('seed')[-1].split('.')[0]); name = f'reference_seed{k}_final'; g = f'/workspace/runs/reference/net{k}/summary.json'
    if name in have or not os.path.exists(g): continue
    s = json.load(open(g)); t = pq.read_table(f); q = np.empty(t.num_rows); q[t['row'].to_numpy()] = t['qr'].to_numpy()
    new.append({'time': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(os.path.getmtime(f))), 'name': name, 'seed': k, 'note': 'matched reference (public TFlaT)', 'epochs': s['epochs'], 'best_epoch': s['best_epoch'], 'training_events_processed': s['events'], 'validation': full(q)})
for f in sorted(glob.glob('/workspace/runs/tflat_no_id/result.json')):          # TFlaT without the identification columns (a trial)
    s = json.load(open(f)); k = s['seed']; name = f'tflat_no_id_seed{k}'
    if name in have: continue
    t = pq.read_table(J(os.path.dirname(f), f'predictions_seed{k}.parquet')); q = np.empty(t.num_rows); q[t['row'].to_numpy()] = t['qr'].to_numpy()
    new.append({'time': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(os.path.getmtime(f))), 'name': name, 'seed': k, 'note': 'public TFlaT without the 160 identification columns, for comparison', 'epochs': s['epochs'], 'best_epoch': s['best_epoch'], 'training_events_processed': s['events'], 'validation': full(q)})
for r in new: print(r['time'], r['name'], 'seed', r['seed'], {k: r['validation'][k] for k in ('eps', 'loss', 'auc', 'C')})
if new and '--dry' not in sys.argv:
    with open(T, 'a') as o: o.writelines(json.dumps(r) + '\n' for r in new)
print(len(new), 'new records' + (' (not written)' if '--dry' in sys.argv else ''))
