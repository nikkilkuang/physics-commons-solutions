"""Run the official checker on a coil file and, if valid and better than the best so far, register it as new best.
usage: record.py coils.json --seed S --command "..." --stage "..." [--force]"""
import argparse, json, os, subprocess, hashlib, shutil, time
W = '/workspace'
BAR = 4.85282e-10


def now():
    return subprocess.run(['date', '-u', '+%Y-%m-%dT%H:%M:%SZ'], capture_output=True, text=True).stdout.strip()


def best_so_far():
    b = None; p = W + '/candidates.jsonl'
    if os.path.exists(p):
        for l in open(p):
            r = json.loads(l)
            if r['valid'] and (b is None or r['Q'] < b['Q']): b = r
    return b


def register(path, seed, command, stage, force=False):
    tmp = '%s/runs/check_tmp/%d_%d' % (W, os.getpid(), time.time_ns()); os.makedirs(tmp)
    shutil.copy(path, tmp + '/coils.json')
    out = subprocess.run(['/opt/venv/bin/python3', '-I', '/task/check.py', tmp], capture_output=True, text=True).stdout.strip()
    r = json.loads(out); sha = hashlib.sha256(open(tmp + '/coils.json', 'rb').read()).hexdigest()
    if not r['valid']:
        shutil.rmtree(tmp); return dict(valid=False, message=r['message'])
    Q = r['objective']; b = best_so_far()
    if b is not None and Q >= b['Q'] and not force:
        shutil.rmtree(tmp); return dict(valid=True, Q=Q, new_best=False, best=b['Q'])
    t = now(); d = '%s/candidates/%s_%.6e' % (W, t.replace(':', '').replace('-', ''), Q); os.makedirs(d, exist_ok=True)
    shutil.move(tmp + '/coils.json', d + '/coils.json'); shutil.rmtree(tmp)
    open(d + '/check.json', 'w').write(out + '\n')
    commit = subprocess.run(['git', '-C', W, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    dirty = bool(subprocess.run(['git', '-C', W, 'status', '--porcelain', 'code'], capture_output=True, text=True).stdout.strip())
    row = dict(time=t, Q=Q, J_coarse=r['coarse']['J'], J_fine=r['fine']['J'], sha256=sha, seed=seed, command=command, stage=stage,
               code_commit=commit + ('+dirty' if dirty else ''), milestone=r['milestone'], valid=True, file=os.path.relpath(d, W) + '/coils.json',
               geometry=dict(length=r['geometry']['total_length_upper'], intercoil=r['geometry']['intercoil_lower'], coil_surface=r['geometry']['coil_surface_lower'],
                             curvature=max(c['curvature_upper'] for c in r['geometry']['coils']), msc=max(c['msc_upper'] for c in r['geometry']['coils'])))
    with open(W + '/candidates.jsonl', 'a') as f: f.write(json.dumps(row) + '\n')
    if b is None or Q < b['Q']:
        os.makedirs(W + '/submission', exist_ok=True)
        shutil.copy(d + '/coils.json', W + '/submission/coils.json'); open(W + '/submission_check.json', 'w').write(out + '\n')
        with open(W + '/log.md', 'a') as f:
            f.write('- %s NEW BEST Q=%.6e (J_coarse %.10e, J_fine %.10e, %s, valid) file %s sha256 %s; seed %s; stage: %s; command: `%s`; code commit %s\n' % (
                t, Q, row['J_coarse'], row['J_fine'], r['milestone'], row['file'], sha[:16], seed, stage, command, row['code_commit']))
        sp = W + '/status.json'; s = json.load(open(sp)) if os.path.exists(sp) else {}
        s['updated'] = t
        s['claim'] = ('new best Q=%.6e below the bar 4.85282e-10' % Q) if Q < BAR - 5e-16 else 'no improvement'
        s['best'] = dict(Q=Q, J_coarse=row['J_coarse'], J_fine=row['J_fine'], diff_to_bar=Q - BAR, ratio_bar_over_Q=BAR / Q, milestone=r['milestone'], file=row['file'])
        json.dump(s, open(sp, 'w'), indent=1)
    return dict(valid=True, Q=Q, new_best=True, file=d)


if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('path'); a.add_argument('--seed', default=''); a.add_argument('--command', default=''); a.add_argument('--stage', default=''); a.add_argument('--force', action='store_true')
    k = a.parse_args(); print(json.dumps(register(k.path, k.seed, k.command, k.stage, k.force)))
