"""replay of the last stages of the submitted design from the logged start points in repro/ (used by reproduce.sh)
usage: CUDA_VISIBLE_DEVICES=g python replay.py finish OUT      exact finishing (finish.py, polish7.py) from repro/last_stage.json
       CUDA_VISIBLE_DEVICES=g python replay.py descent OUT     the batched descent before it (deep.py) from repro/deep_stage.json, then the exact finishing
Writes OUT/coils.json and OUT/check_replay.json (output of check.py)"""
import os, sys, json, time, subprocess
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '2')
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; sys.path.insert(0, W + 'code')
import numpy as np


def descent(a):
    import deep; D = deep.Deep(); x = np.array(a['x0'])[None]; ramp = a['step'] == 'ramp'; CC, CC0, NR = D.lim['cc'], 0.02, 200; S = D.init(x, np.full(1, CC0 if ramp else CC), np.full(1, (CC - CC0) / NR if ramp else 0.0)); n = 0; t = time.time()
    while n < a['its']:
        S, H = D.run(S, 50 if a['its'] - n >= 50 else 10); n += 50 if a['its'] - n >= 50 else 10
        if n % 200 == 0 or n >= a['its']: print('  batched descent, iteration %4d: J %.6e, violation %.0e, %.0f s' % (n, float(H['J'][-1][0]), float(H['viol'][-1][0]), time.time() - t), flush=True)
    return np.asarray(S['x'])[0]


if __name__ == '__main__':
    mode, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); a = json.load(open(W + 'repro/last_stage.json')); x = np.array(a['x0'])
    if mode == 'descent': d = json.load(open(W + 'repro/deep_stage.json')); print('start of the batched descent: %s, logged end value J %.6e after %d iterations' % (d['tag'], d['J'], d['its'])); x = descent(d)
    import finish, polish7 as p7, coilbase as cb; finish.CFG.update(a.get('cfg') or dict(NS=800)); t = time.time(); x, J, vio, H = finish.smooth(p7.Polisher(poly=False), x); print('smooth contacts: %d iterations, J %.6e -> %.6e, %.0f s' % (len(H), H[0][0], J, time.time() - t), flush=True)
    y, Je, ok = finish.polygons(p7.Polisher(poly=True), x); print('polygons of check.py: J %.6e, strictly feasible %s, %.0f s' % (Je, ok, time.time() - t), flush=True); cb.save_coils(out + '/coils.json', y[:396].reshape(4, 3, 33), np.r_[1.0, y[396:]])
    q = json.loads(subprocess.run([sys.executable, '-I', '/task/check.py', out], capture_output=True, text=True).stdout); json.dump(q, open(out + '/check_replay.json', 'w')); s = json.load(open(W + 'submission_check.json')); u, v = (np.array(json.load(open(f + '/coils.json'))['coils']) for f in (out, W + 'submission'))
    print('replayed: Q', q.get('objective'), 'valid', q['valid'], '| submitted: Q', s['objective'], '| largest coefficient difference %.1e m' % np.abs(u - v).max())
