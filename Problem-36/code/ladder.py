"""carry a population of designs through a sequence of length limits to the true one; every level is a funnel search (evo7) seeded with the best funnels of the level before.
usage: CUDA_VISIBLE_DEVICES=g python ladder.py NAME SEED BASE.json FIRST_ARCHIVE.npz MINUTES L1 L2 ... (resumable: finished levels have a DONE file)"""
import sys, json, os, subprocess, time, datetime
name, seed, base, first, minutes, levels = sys.argv[1], int(sys.argv[2]), json.load(open(sys.argv[3])), sys.argv[4], float(sys.argv[5]), [float(v) for v in sys.argv[6:]]; W = '/workspace/'; prev = first
for k, L in enumerate(levels):
    out = 'runs/%s_L%d' % (name, round(1000 * L)); cfg = 'runs/%s_L%d.json' % (name, round(1000 * L))
    if not os.path.exists(W + out + '/DONE'):
        c = dict(base); c.pop('import', None); c.update(lim=dict(base.get('lim', {}), L0=L), nrand=0, import_div=[[prev, 300, 0.2]], pmin=1e12, nmax=1e12); json.dump(c, open(W + cfg, 'w'), indent=1)
        last = k == len(levels) - 1; h = minutes / 60 * (2 if last else 1); print(datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M:%S'), 'level', L, out, 'hours', h, flush=True)
        r = subprocess.run([sys.executable, 'code/evo7.py', out, str(seed + k), str(h), cfg], cwd=W)
        if r.returncode or os.path.exists(W + 'runs/%s_STOP' % name): print('stopped', r.returncode, flush=True); sys.exit(1)
        open(W + out + '/DONE', 'w').write('ok')
    A = json.load(open(W + out + '/archive.json')); print(datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M:%S'), 'level', L, 'best', sorted({(round(a['F'], 3), a['niche']) for a in A})[:6], flush=True); prev = out + '/archive.npz'
