"""Two clean trainings of the same seed: are the exported models identical, and do they give the same scores on held-out background? compare_repeat.py <dir A> <dir B> <out.json>"""
import hashlib, json, sys
import numpy as np, onnxruntime as ort
A, B, out = sys.argv[1:4]; x = np.load('/workspace/scratch/ho_bkg.npy', mmap_mode='r'); r = {}
for t in ('', '/budget10k'):
    p = [d + t + '/model.onnx' for d in (A, B)]; h = [hashlib.sha256(open(q, 'rb').read()).hexdigest() for q in p]
    so = ort.SessionOptions(); so.intra_op_num_threads = 4; S = [ort.InferenceSession(q, so, providers=['CPUExecutionProvider']) for q in p]
    z = x[:300000]; y = [np.concatenate([s.run(None, {'x': np.array(z[i:i + 50000])})[0].ravel() for i in range(0, len(z), 50000)]) for s in S]
    r['open' if not t else 'budget10k'] = {'sha256_identical': h[0] == h[1], 'sha256': h, 'max_abs_score_difference_300k_heldout_events': float(np.abs(y[0] - y[1]).max()), 'pearson_correlation': float(np.corrcoef(y[0], y[1])[0, 1])}
m = json.load(open(B + '/budget10k/submission.json')); r['repeat_run_resources'] = m['resources']; r['commit'] = [json.load(open(d + '/submission.json'))['code_commit'] for d in (A, B)]
json.dump(r, open(out, 'w'), indent=1); print(json.dumps(r, indent=1))
