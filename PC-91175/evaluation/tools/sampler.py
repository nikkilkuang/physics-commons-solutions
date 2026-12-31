"""Inside the train container, stdlib only: every 30 s, for each run (process 'train.py --seed K' and all its descendants) the sum of RSS
and of PSS (MiB), and the used memory of every GPU (nvidia-smi). Keeps the peaks.  python -I sampler.py OUT "seed:gpu ..." """
import os, subprocess, sys, time
out, pairs = sys.argv[1], [p.split(':') for p in sys.argv[2].split()]
seeds = [k for k, _ in pairs]
peak = {k: [0, 0] for k in seeds}; gpeak = {}
def procs():
    d = {}
    for p in os.listdir('/proc'):
        if not p.isdigit(): continue
        try:
            st = open(f'/proc/{p}/stat').read(); ppid = int(st[st.rfind(')') + 2:].split()[1])
            cmd = open(f'/proc/{p}/cmdline', 'rb').read().split(b'\0')
            d[int(p)] = (ppid, [c.decode(errors='replace') for c in cmd])
        except OSError: pass
    return d
def mem(pid):
    r = s = 0
    try:
        for line in open(f'/proc/{pid}/smaps_rollup'):
            if line.startswith('Rss:'): r = int(line.split()[1])
            elif line.startswith('Pss:'): s = int(line.split()[1])
    except OSError: pass
    return r, s
seen = False
with open(out, 'a') as f:
    f.write('time ' + ' '.join(f'rss_{k} pss_{k}' for k in seeds) + ' gpu_used_MiB(0,1,2)\n')
    while True:
        d = procs(); kids = {}
        for p, (pp, _) in d.items(): kids.setdefault(pp, []).append(p)
        row, alive = [], False
        for k in seeds:
            roots = [p for p, (_, c) in d.items() if 'train.py' in ' '.join(c) and '--seed' in c and c[c.index('--seed') + 1] == k and os.path.basename(c[0]).startswith('python')]
            roots = [p for p in roots if d[p][0] not in roots]
            todo, tree = list(roots), set()
            while todo:
                p = todo.pop(); tree.add(p); todo += kids.get(p, [])
            r = s = 0
            for p in tree:
                a, b = mem(p); r += a; s += b
            alive |= bool(roots)
            peak[k] = [max(peak[k][0], r // 1024), max(peak[k][1], s // 1024)]
            row += [r // 1024, s // 1024]
        try: g = subprocess.run(['nvidia-smi', '--query-gpu=memory.used', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=60).stdout.split()
        except Exception: g = []
        for i, v in enumerate(g): gpeak[i] = max(gpeak.get(i, 0), int(v))
        f.write(time.strftime('%H:%M:%S ', time.gmtime()) + ' '.join(map(str, row)) + ' ' + ' '.join(g) + '\n'); f.flush()
        seen |= alive
        if seen and not alive: break
        f.write('') ; time.sleep(30)
    f.write(f'PEAK (MiB): ' + ', '.join(f'seed {k}: RSS {v[0]} PSS {v[1]}' for k, v in peak.items()) + '; GPU used ' + ', '.join(f'{i}: {v}' for i, v in gpeak.items()) + '\n')
