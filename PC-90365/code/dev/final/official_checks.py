"""Every part of the task's check.py that needs no test cache, applied to all submission folders with check.py's own functions: manifest, model inspection, stored-number limit of the track,
output shape and finiteness (its runner, on train-background events). No test file exists in this container."""
import json, os, sys; sys.path.insert(0, '/task')
import numpy as np, check
x = np.load('/data/public/train_background.npy', mmap_mode='r')[:524288]; out = {}; bad = 0
for track, top in (('open', '/workspace/submission'), ('budget10k', '/workspace/submission_budget10k')):
    for d in (top, *(f'{top}/seed{k}' for k in (1, 2, 3))):
        meta = json.load(open(d + '/submission.json')); info, err = check.inspect_model(d + '/model.onnx'); e = check.check_manifest(d, meta)
        y = check.run_model(d + '/model.onnx', {'b': x})['b']
        r = {'files': sorted(os.listdir(d)), 'manifest_error': e, 'inspect_error': err, 'stored_numbers': info['params'] if info else None, 'limit': check.TRACKS[track]['max_numbers'], 'finite': bool(np.isfinite(y).all()), 'constant': bool((y == y[0]).all()), 'n': len(y), 'seed': meta['seeds'], 'commit': meta['code_commit']}
        r['ok'] = e is None and err is None and r['stored_numbers'] <= r['limit'] and r['finite'] and not r['constant']; bad += not r['ok']
        out[d] = r; print(d, json.dumps(r), flush=True)
json.dump(out, open('/workspace/final/eval/official_checks.json', 'w'), indent=1); print('ALL OK' if not bad else f'{bad} FAILED')
