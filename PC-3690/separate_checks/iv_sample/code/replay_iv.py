"""Replay selected marked-tree records with the instrumented builds; verify byte-identical
outputs against the stored records; keep the instrumentation dump (.iv) for the checker.
usage: replay_iv.py BOXDATA CLEAN SAMPLE.json JOBS [chain]"""
import hashlib, json, os, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
SRC, CLEAN, SAMPLE, JOBS = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), int(sys.argv[4])
CHAIN = len(sys.argv) > 5 and sys.argv[5] == 'chain'
BUILD = Path(__file__).resolve().parent.parent / 'build'
DST = CLEAN / 'solution' / 'data'
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def copy(rel):
    s, d = SRC / rel, DST / rel
    if not d.exists():
        d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(s, d)
    return d
for rel in ['pivot_charts/14_0_0_least/input.txt', 'pivot_charts/14_0_0_least/packets.txt',
            'pivot_charts/14_0_0_least/physical_charges.txt', 'pivot_charts/tangent_table.txt',
            'pivot_charts/aux_centers.bin', 'marked_tree/convex_heat/table7/table.txt']:
    copy(rel)
for ij in ['marked_tree/continuation/input_identity.json', 'marked_tree/third/continuation/input_identity.json']:
    ident = json.loads((SRC / ij).read_text())
    for k, h in ident['inputs'].items():
        assert sha(DST / k) == h, k
sample = json.loads(SAMPLE.read_text())
jobs = {}
for forest, v in sample['forests'].items():
    for s in v['samples']:
        jobs.setdefault((forest, s['record']), []).append(s['local'])
def run(job):
    (forest, rel), want = job
    recp = SRC / 'marked_tree' / rel
    rec = json.loads(recp.read_text())
    src = rec['source']
    if src != 'ROOT':
        assert src.startswith('/workspace/solution/data/')
        src = str(copy(src[len('/workspace/solution/data/'):]))
    out = CLEAN / 'out' / forest / Path(rel).with_suffix('')
    out.parent.mkdir(parents=True, exist_ok=True)
    wf = out.with_suffix('.want'); wf.write_text('\n'.join(map(str, sorted(want))) + '\n')
    env = {'PATH': '/usr/bin:/bin', 'IV_OUT': str(out.with_suffix('.iv')), 'IV_WANT': str(wf)}
    if CHAIN: env['IV_CHAIN'] = '1'
    exe = BUILD / rec['tag'] / 'tree_iv'
    cmd = [str(exe), str(DST / 'pivot_charts/14_0_0_least'), src, rec['first'], rec['stop'], rec['depth'], rec['cap'],
           str(out), *rec['params']]
    t0 = time.time()
    r = subprocess.run(list(map(str, cmd)), capture_output=True, env=env, cwd=str(CLEAN))
    dt = time.time() - t0
    ok = r.returncode == 0
    same = ok and r.stdout.decode().strip() == rec['summary'] and \
        out.with_suffix('.tsv').read_bytes() == recp.with_suffix('.tsv').read_bytes() and \
        out.with_suffix('.bin').read_bytes() == recp.with_suffix('.bin').read_bytes() and \
        sha(recp.with_suffix('.tsv')) == rec['report_sha256'] and sha(recp.with_suffix('.bin')) == rec['frontier_sha256']
    out.with_suffix('.bin').unlink(missing_ok=True)
    return dict(forest=forest, record=rel, tag=rec['tag'], rc=r.returncode, identical=same, seconds=round(dt, 2),
                stored_elapsed=rec.get('elapsed'), want=len(want), err=r.stderr.decode()[-300:])
res = []
with ThreadPoolExecutor(JOBS) as pool:
    for r in pool.map(run, sorted(jobs.items(), key=lambda kv: -json.loads((SRC/'marked_tree'/kv[0][1]).read_text()).get('elapsed', 0))):
        res.append(r); print(json.dumps(r), flush=True)
(CLEAN / ('replay_' + SAMPLE.stem + '.json')).write_text(json.dumps(res, indent=1))
print('records', len(res), 'identical', sum(r['identical'] for r in res))
