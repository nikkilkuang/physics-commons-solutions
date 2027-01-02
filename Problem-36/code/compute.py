"""docs/compute.md from the logs: GPU-hours (utilisation samples of nvidia-smi, one per minute, logs/gpu_util.csv; before 10:21 UTC wall times of the runs), CPU-hours (cgroup), iterations per run"""
import json, glob, os, time
import numpy as np
W = '/workspace/'; B0 = 10.2                                                 # GPU-hours until 2026-12-31T10:21Z: sum of the wall times recorded by the runs of that time (eight short early runs recorded none)
def relaxed():
    """searches in the two landscapes in which the coil-coil limit acts only for some pairs, {kind: [designs, iterations of one design]}; exploration engine: age at which each design was dropped, batched SQP engine: counted"""
    q = {}
    for f in sorted(glob.glob(W + 'runs/ss_*/log.jsonl') + glob.glob(W + 'runs/sq_*/log.jsonl')):
        a = [json.loads(l) for l in open(f) if l.strip()]; e = [a[i] for i in range(len(a)) if i + 1 == len(a) or a[i + 1]['t'] < a[i]['t']]; d = os.path.basename(os.path.dirname(f)); k = 'changed copies of known minima (`runs/ss_hop*`, `runs/sq_hop*`)' if 'hop' in d else 'coils exchanged between known minima, systematic list (`runs/sq_cross*`)' if 'cross' in d else 'two coils of a known minimum with two random ones (`runs/sq_mix*`)' if 'mix' in d else 'random designs (`runs/ss_skel*`, `runs/ss_cal*`)'; v = q.setdefault(k, [0, 0.0])
        for r in e: v[0] += r['done']; v[1] += sum(n * (350 if a == 'k' else int(a)) for a, n in r['died'].items()) + r['passed'] * (500 if 'cal' in d else 600)
    n = m = 0
    for f in glob.glob(W + 'runs/sm_*/semi.npz') + glob.glob(W + 'runs/sp_*/semi.npz') + [W + 'runs/th_calib/semi1.npz']:
        z = np.load(f); n += len(z['phi']); m += int(z['its'].sum()) if 'its' in z.files else 0
    q['batched descents of the survivors, of the archives and of the closed designs (`runs/sm_*`, `runs/sp_*`)'] = [n, float(m)]; return q


def main():
    n = 0; u = 0.0; busy = 0
    for l in open(W + 'logs/gpu_util.csv'):
        p = l.split(',')
        if len(p) > 2 and '%' in p[2]: v = float(p[2].replace('%', '')); n += 1; u += v / 100; busy += v >= 50
    cpu = [int(l.split()[1]) for l in open('/sys/fs/cgroup/cpu.stat') if l.startswith('usage_usec')][0] / 3.6e9; R = []
    for f in sorted(glob.glob(W + 'runs/*/state.json') + glob.glob(W + 'runs/*/i*/state.json')):
        try: s = json.load(open(f)); R.append((os.path.relpath(os.path.dirname(f), W + 'runs'), s.get('nit', 0) / 1e6, s.get('counter', 0), s.get('best')))
        except Exception: pass
    rate = []
    for f in glob.glob(W + 'runs/stage_*/state.json'):
        q = json.load(open(f))
        if q.get('wall', 0) > 1000 and q['nit'] > 5e6: rate.append(q['nit'] / q['wall'])
    tot = sum(r[1] for r in R); big = sorted(R, key=lambda r: -r[1])[:14]; now = time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime())
    def its(pat):
        """iterations and designs of the batched descents from their result files"""
        a = m = 0
        for f in glob.glob(W + pat):
            for l in open(f):
                try: a += json.loads(l)['its']; m += 1
                except Exception: pass
        return a / 1e6, m
    dp = [(d, *its('runs/%s/res_*.jsonl' % d)) for d in sorted(os.listdir(W + 'runs')) if glob.glob(W + 'runs/%s/res_*.jsonl' % d)] + [(d, *its('runs/%s/log_*.jsonl' % d)) for d in sorted(os.listdir(W + 'runs')) if glob.glob(W + 'runs/%s/log_*.jsonl' % d)]; dp = [q for q in dp if q[2]]; rc = its('runs/race_*/rows.jsonl')
    t = '## Compute used\n\nStatus %s.\n\n| Quantity | Value |\n|---|---|\n| hardware | 2 x NVIDIA A100-SXM4-40GB, 16 CPU cores |\n| GPU-hours occupied (two GPUs) | %.1f (about %.0f before 10:21 UTC on 31 Dec, sum of the recorded wall times of the runs; then %.1f from one utilisation sample per GPU and minute) |\n| mean GPU utilisation since 10:21 UTC | %.0f %% (%.0f %% of the samples above 50 %%) |\n| CPU-hours (all processes of the container) | %.1f |\n| Levenberg-Marquardt iterations of one design (staged searches, runs with a state file) | %.0f million |\n| SQP iterations of one design in the batched descents (`deep.py`) | %.1f million |\n\n' % (now, B0 + n / 60, B0, n / 60, 100 * u / max(n, 1), 100 * busy / max(n, 1), cpu, tot, sum(q[1] for q in dp))
    t += '| Throughput (one A100, FP64, 399 variables) | Value |\n|---|---|\n| exploration engine (`lm_engine3.py`), full exploration fidelity (nq 128, 20 x 48 points on a half period), batch 256, free GPU | 4,004 design-iterations/s |\n| the same, coarse fidelity | 6,548 design-iterations/s |\n| staged searches as run (mixed fidelity, with all bookkeeping; mean of every run `stage_*`) | RATE design-iterations/s |\n| batched SQP engine (`deep.py`: nq 144, 20 x 40 points, all limits as constraints), batch 64 / 128 / 256, free GPU | 509 / 729 / 765 design-iterations/s |\n| the same in the searches, with bookkeeping and the exact finisher beside it (mean of every process of the runs gr_a, hop_b, hop_c) | DEEP design-iterations/s |\n| exact polisher (`polish7.py`), 8 processes on one GPU | 26 design-iterations/s |\n\n'
    t += 'Largest staged runs (million iterations; children started):\n\n| Run | Million iterations | Starts |\n|---|---|---|\n' + '\n'.join('| %s | %.1f | %s |' % (r[0], r[1], '{:,}'.format(r[2])) for r in big[:8]) + '\n\nRuns at the deep level (batched descents; finished descents):\n\n| Run | Million iterations | Descents |\n|---|---|---|\n' + '\n'.join('| %s | %.2f | %s |' % (q[0], q[1], '{:,}'.format(q[2])) for q in sorted(dp, key=lambda q: -q[1])[:12]) + '\n'
    import numpy as np
    t += '\n\nSearches in the two landscapes in which the coil-coil limit acts only for some of the pairs (1 Jan, from 10:26 UTC):\n\n| Start designs | Designs | Million iterations |\n|---|---|---|\n' + '\n'.join('| %s | %s | %.1f |' % (k, '{:,}'.format(v[0]), v[1] / 1e6) for k, v in relaxed().items()) + '\n'
    import re; dm = []
    for f in ('gr_a_g0', 'gr_a_g1', 'hop_b_g0', 'hop_b_g1', 'hop_c_g0'): v = [int(a) for a in re.findall(r'(\d+) it/s', open(W + 'logs/%s.log' % f).read())]; dm.append(sum(v) / len(v))
    t = t.replace('DEEP', '%d to %d' % (round(min(dm), -1), round(max(dm), -1))); t = t.replace('RATE', '%s to %s' % tuple('{:,}'.format(int(round(v, -2))) for v in (min(rate), max(rate)))); open(W + 'docs/compute.md', 'w').write(t); return t
if __name__ == '__main__': print(main())
