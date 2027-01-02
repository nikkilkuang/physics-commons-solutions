"""Instrumented replay of one seeded random reflection-chart record per chart (records with recorded
runtime <= MAXSEC), byte comparison with the stored outputs, and a seeded uniform sample of the
dumped terminal boxes.  usage: replay_reflect_iv.py BOX CLEAN SEED MAXSEC PER_CHART JOBS"""
import filecmp, json, random, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
BOX, CLEAN = Path(sys.argv[1]), Path(sys.argv[2]); SEED, MAXSEC, PER, JOBS = int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
PC = BOX / 'solution/data/pivot_charts'; W = '/workspace/'
SRC = Path(__file__).resolve().parent.parent / 'rbuild' / 'src'
def rel(p): return p[len(W):] if p.startswith(W) else p
def fetch(p):
    d = CLEAN / rel(p); s = BOX / rel(p)
    if s.exists() and not d.exists():
        d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(s, d)
    return d
def build():
    man = json.loads((PC / 'ten_replay_build.json').read_text()); exes = {}
    for name, meta in man['executables'].items():
        exe = CLEAN / 'bin' / name; exe.parent.mkdir(parents=True, exist_ok=True)
        if not exe.exists(): subprocess.run(['g++', *meta['flags'], str(SRC / 'pivot_batch.cpp'), '-o', str(exe)], check=True)
        exes[name] = exe
    return exes
def run(job):
    chart, f, exes = job
    rec = json.loads((BOX / rel(f)).read_text()); cmd = list(rec['command'])
    name = Path(cmd[0]).name; cmd[0] = str(exes[name])
    for i in (1, 2, 3, 4):
        if cmd[i] != 'ROOT': cmd[i] = str(fetch(cmd[i]))
    pk = rec['command'][2]
    for cand in (pk.rsplit('/', 1)[0] + '/physical_charges.txt', pk.rsplit('/', 2)[0] + '/physical_charges.txt'): fetch(cand)
    fetch(rec['command'][1].rsplit('/', 2)[0] + '/aux_centers.bin') if False else None
    old = BOX / rel(rec['command'][9]); new = CLEAN / 'out' / rel(rec['command'][9])
    new.parent.mkdir(parents=True, exist_ok=True); cmd[9] = str(new)
    ivf = str(new) + '.iv'
    r = subprocess.run(cmd, cwd=str(CLEAN), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env={'PATH': '/usr/bin:/bin', 'IV_OUT': ivf})
    logok = r.stdout == (BOX / rel(f)).with_suffix('.log').read_bytes()
    same = {ext: filecmp.cmp(str(new) + ext, str(old) + ext, shallow=False) for ext in ('.txt', '.bin', '.samples')}
    nterm = sum(1 for line in open(ivf) if line.startswith('R '))
    return dict(chart=chart, record=f, exe=name, rc=r.returncode, nodes=rec['nodes'], leaves=rec['leaves'], seconds=rec.get('seconds'),
                log=logok, **same, dumped_terminal=nterm, input=rec['command'][1], iv=ivf)
c = json.loads((PC / 'census_10_300.json').read_text()); rng = random.Random(SEED); picks = []
for z in c['closed']:
    recs = [(f, json.loads((BOX / rel(f)).read_text())) for f in z['files']]
    recs = [(f, r) for f, r in recs if sum(r['leaves'][1:6]) > 0]
    fs = [f for f, r in recs if r.get('seconds', 0) <= MAXSEC]
    if not fs: fs = [min(recs, key=lambda fr: fr[1].get('seconds', 0))[0]]
    picks.append((z['chart'], rng.choice(fs)))
exes = build(); res = []
with ThreadPoolExecutor(JOBS) as pool:
    for r in pool.map(run, [(ch, f, exes) for ch, f in picks]): res.append(r); print(json.dumps(r), flush=True)
samples = []
for r in res:
    lines = [l for l in open(r['iv']) if l.startswith('R ')]
    k = min(PER, len(lines))
    for idx in sorted(rng.sample(range(len(lines)), k)):
        t = lines[idx].split()
        samples.append(dict(chart=r['chart'], record=r['record'], input=r['input'], index=idx, depth=int(t[1]), type=int(t[2]), need=int(t[3]),
                            box=[float.fromhex(x) for x in t[4:]]))
(CLEAN / 'reflection_sample.json').write_text(json.dumps(dict(seed=SEED, maxsec=MAXSEC, per_chart=PER, records=res, samples=samples), indent=1))
print('records', len(res), 'all identical', all(r['rc'] == 0 and r['log'] and r['.txt'] and r['.bin'] and r['.samples'] for r in res), 'samples', len(samples))
