#!/usr/bin/env python3
"""Replay records of the fifteen ten-dimensional reflection charts from the frozen sources.

Written for this submission (not by the run). It builds the four executables of
solution/data/pivot_charts/ten_replay_build.json from solution/pivot_batch.cpp (with the run's compiler, Zig 0.14.1
from the PyPI package `ziglang`, default, or the system g++), reruns the selected records of census_10_300.json and
compares, for each record,
  - the program's output (stdout and stderr) with the stored .log,
  - the sha256 of the regenerated .bin (frontier), .txt (report) and .samples with the digests of the record's pinned
    replay proof (solution/data/pivot_charts/ten_replay_parts_pinned/...).
A record whose source is not ROOT reads its parent's frontier. The parent is replayed first in the same run and its
regenerated frontier is used (after its digest has been checked), so a chart is re-derived from its root.

  python3 -I replay_reflection.py --root <copy> --out <dir> (--roots | --sample N [--seed S] | --cert | --all | --record REL ...)
                                  [--jobs J]
                                  [--compiler zig|g++]

--roots: the 15 chart roots (7 charts are complete in their root record); --sample N: the roots and N random records
whose chart inputs are in solution/data/, with their ancestors; --cert: every record whose chart inputs are
in solution/data/ (the *_all_cert folders), with their ancestors; --all: all 2,369 records (needs also the chart inputs
of records/reflection_inputs.tar.xz.part*, unpacked by tools/unpack_chart_inputs.py). <copy> is a copy of the materials
after tools/unpack_records.py.
Nothing is written outside <out>. Exit code 0 only if every selected record matches.
"""
import argparse, hashlib, json, random, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor, FIRST_COMPLETED, wait
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--root', required=True, type=Path)
ap.add_argument('--out', required=True, type=Path)
g = ap.add_mutually_exclusive_group(required=True)
g.add_argument('--roots', action='store_true')
g.add_argument('--cert', action='store_true')
g.add_argument('--all', action='store_true')
g.add_argument('--record', action='append')
g.add_argument('--sample', type=int, help='the 15 roots and N random records with inputs in solution/data/')
ap.add_argument('--seed', type=int, default=20270102)
ap.add_argument('--jobs', type=int, default=1)
ap.add_argument('--compiler', choices=['zig', 'g++'], default='zig')
a = ap.parse_args()

ROOT = a.root.resolve()
SOL = ROOT / 'solution'
P = SOL / 'data' / 'pivot_charts'
OUT = a.out.resolve()
OUT.mkdir(parents=True, exist_ok=True)


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def rel(p):
    """Path of a recorded argument relative to the run's folder (/workspace in the run)."""
    if p.startswith('/workspace/'):
        p = p[len('/workspace/'):]
    assert not p.startswith('/') and '..' not in p, p
    return p


man = json.loads((P / 'ten_replay_build.json').read_text())
build_dir = OUT / 'build'
build_dir.mkdir(exist_ok=True)


def compile_all():
    cc = [sys.executable, '-I', '-m', 'ziglang', 'c++'] if a.compiler == 'zig' else ['g++']
    exes = {}
    for name, meta in man['executables'].items():
        assert meta['source'] == 'solution/pivot_batch.cpp'
        exe = build_dir / name
        t0 = time.time()
        subprocess.run([*cc, *meta['flags'], str(SOL / 'pivot_batch.cpp'), '-o', str(exe)], check=True, cwd=str(build_dir))
        exes[name] = dict(exe=str(exe), executable_sha256=sha(exe), original_executable=meta['executable_sha256'],
                          compile_seconds=round(time.time() - t0, 1))
    return exes


census = json.loads((P / 'census_10_300.json').read_text())
records = {}          # rel path of record json -> record
for z in census['closed']:
    for f in z['files']:
        r = rel(f)
        records[r] = json.loads((ROOT / r).read_text())
out_of = {rel(r['command'][9]) + '.bin': k for k, r in records.items()}   # frontier file -> producing record


def parent(k):
    s = records[k]['command'][4]
    return None if s == 'ROOT' else out_of[rel(s)]


def inputs_present(k):
    c = records[k]['command']
    return all((ROOT / rel(x)).exists() for x in c[1:4])


if a.roots:
    pick = {k for k in records if parent(k) is None}
elif a.all:
    pick = set(records)
elif a.cert:
    pick = {k for k in records if '_all_cert/' in records[k]['command'][1]}
elif a.sample:
    cert = sorted(k for k in records if '_all_cert/' in records[k]['command'][1] and parent(k) is not None)
    pick = {k for k in records if parent(k) is None} | set(random.Random(a.seed).sample(cert, a.sample))
else:
    pick = set(a.record)
closure = set()
for k in pick:                      # add ancestors, which produce the sources
    while k is not None and k not in closure:
        closure.add(k)
        k = parent(k)
missing = sorted(k for k in closure if not inputs_present(k))
assert not missing, f'{len(missing)} records need chart inputs that are not in the copy, e.g. {missing[:3]}'
exes = compile_all()
print(json.dumps(dict(records=len(closure), compiler=a.compiler,
                      builds={n: {k: v for k, v in e.items() if k != 'exe'} for n, e in exes.items()})), flush=True)
regen = OUT / 'regen'


def run(k):
    r = records[k]
    cmd = list(r['command'])
    cmd[0] = exes[Path(cmd[0]).name]['exe']
    for i in (1, 2, 3):
        cmd[i] = str(ROOT / rel(cmd[i]))
    if cmd[4] != 'ROOT':
        cmd[4] = str(regen / rel(cmd[4]))
    target = regen / rel(r['command'][9])
    target.parent.mkdir(parents=True, exist_ok=True)
    cmd[9] = str(target)
    proof = json.loads((P / 'ten_replay_parts_pinned' / Path(k).relative_to('solution/data/pivot_charts')).read_text())
    assert proof['command'] == r['command'] and proof['digests'][0] == sha(ROOT / k)
    t0 = time.time()
    p = subprocess.run(cmd, cwd=str(OUT), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    dt = time.time() - t0
    log_ok = p.stdout == (ROOT / k).with_suffix('.log').read_bytes()
    d = proof['digests']
    got = [sha(str(target) + x) if Path(str(target) + x).exists() else None for x in ('.bin', '.txt', '.samples')]
    res = dict(record=k, exe=Path(r['command'][0]).name, rc=p.returncode, nodes=r['nodes'], seconds=round(dt, 2),
               stored_seconds=round(r.get('seconds', 0), 2), log=log_ok, bin=got[0] == d[6], txt=got[1] == d[7],
               samples=got[2] == d[8])
    res['match'] = bool(p.returncode == 0 and log_ok and res['bin'] and res['txt'] and res['samples'])
    return res


# run in dependency order: a record starts when its parent has matched
children = {}
for k in closure:
    children.setdefault(parent(k), []).append(k)
ready = sorted(children.get(None, []))
res, done = [], {}
t0 = time.time()
with open(OUT / 'records.jsonl', 'w') as log, ThreadPoolExecutor(a.jobs) as pool:
    live = {}
    while ready or live:
        while ready and len(live) < a.jobs:
            k = ready.pop(0)
            live[pool.submit(run, k)] = k
        for fut in wait(live, return_when=FIRST_COMPLETED).done:
            k = live.pop(fut)
            r = fut.result()
            res.append(r)
            log.write(json.dumps(r) + '\n')
            log.flush()
            if r['match']:
                ready.extend(sorted(children.get(k, [])))
            # frontiers of matched leaves of the selection are no longer needed
            if r['match'] and not children.get(k):
                for x in ('.bin', '.txt', '.samples'):
                    q = Path(str(regen / rel(records[k]['command'][9])) + x)
                    if q.exists():
                        q.unlink()
skipped = len(closure) - len(res)
summ = dict(compiler=a.compiler, records=len(closure), replayed=len(res), matched=sum(r['match'] for r in res),
            skipped_after_mismatch=skipped, nodes=sum(r['nodes'] for r in res),
            seconds=round(sum(r['seconds'] for r in res), 1), stored_seconds=round(sum(r['stored_seconds'] for r in res), 1),
            wall_seconds=round(time.time() - t0, 1), mismatches=[r['record'] for r in res if not r['match']],
            builds={n: {k: v for k, v in e.items() if k != 'exe'} for n, e in exes.items()})
(OUT / 'summary.json').write_text(json.dumps(summ, indent=1) + '\n')
print(json.dumps({k: v for k, v in summ.items() if k != 'builds'}), flush=True)
sys.exit(0 if summ['matched'] == summ['records'] else 1)
