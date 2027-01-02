#!/usr/bin/env python3
"""Replay records of the two marked-plane forests (Wilson E_(1,0) and third weight E3) from the frozen sources.

Written for this submission (not by the run). It rebuilds each frozen source archive of
solution/data/marked_tree/builds/ with the run's compiler (Zig 0.14.1 from the PyPI package `ziglang`, default) or the
system g++, with the archived flags, reruns the selected records from their stored source frontiers and compares
  - the program's one-line summary with the record's `summary`,
  - the sha256 of the regenerated report (.tsv) with `report_sha256`,
  - the sha256 of the regenerated frontier (.bin) with `frontier_sha256`.
The source frontier of every non-root record is the parent's stored frontier, whose sha256 is in turn checked by the
parent's replay, so replaying every record (--all) re-derives the whole forest from the root.

  python3 -I replay_marked.py --root <copy> --forest Wilson|E3 --out <dir> (--all | --sample N [--seed S] | --record REL ...)
                              [--jobs J] [--compiler zig|g++]

<copy> is a copy of the materials after `tools/unpack_records.py` (it must contain solution/data/marked_tree/... with
the record files). Nothing is written outside <out>. Output: <out>/records.jsonl (one line per record) and
<out>/summary.json; exit code 0 only if every selected record matches.
"""
import argparse, hashlib, json, os, random, subprocess, sys, tarfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--root', required=True, type=Path)
ap.add_argument('--forest', required=True, choices=['Wilson', 'E3'])
ap.add_argument('--out', required=True, type=Path)
g = ap.add_mutually_exclusive_group(required=True)
g.add_argument('--all', action='store_true')
g.add_argument('--sample', type=int)
g.add_argument('--record', action='append')
ap.add_argument('--seed', type=int, default=20270102)
ap.add_argument('--jobs', type=int, default=1)
ap.add_argument('--compiler', choices=['zig', 'g++'], default='zig')
a = ap.parse_args()

DATA = a.root.resolve() / 'solution' / 'data'
M = DATA / 'marked_tree'
FOREST = M / 'third' if a.forest == 'E3' else M
DOMAIN = DATA / 'pivot_charts' / '14_0_0_least'
WS = '/workspace/solution/data/'
OUT = a.out.resolve()
OUT.mkdir(parents=True, exist_ok=True)


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


# inputs: the five files named in the forest's input identity
ident = json.loads((FOREST / 'continuation' / 'input_identity.json').read_text())
for rel, h in ident['inputs'].items():
    assert sha(DATA / rel) == h, f'input {rel} differs from input_identity.json'
heat = M / 'convex_heat' / 'table7' / 'table.txt'
assert heat.exists(), 'convex heat table missing'


def compiler():
    if a.compiler == 'zig':
        return [sys.executable, '-I', '-m', 'ziglang', 'c++']
    return ['g++']


def build(tag):
    meta = json.loads((M / 'builds' / (tag + '.json')).read_text())
    arch = M / 'builds' / (tag + '.tar.gz')
    assert sha(arch) == meta['archive_sha256'], f'archive {tag}'
    dest = OUT / 'build' / tag
    dest.mkdir(parents=True, exist_ok=True)
    with tarfile.open(arch) as tar:
        names = tar.getnames()
        assert set(names) == set(meta['files']), f'archive {tag}: file list'
        for n in names:
            assert '/' not in n and not n.startswith('.')
            b = tar.extractfile(n).read()
            assert hashlib.sha256(b).hexdigest() == meta['files'][n], f'archive {tag}: {n}'
            (dest / n).write_bytes(b)
    flags = meta['flags']
    assert '-UNDEBUG' in flags and '-ffp-contract=off' in flags
    exe = dest / 'tree'
    t0 = time.time()
    subprocess.run([*compiler(), *flags, str(dest / meta.get('entry', 'pivot_marked_tree.cpp')), '-o', str(exe)],
                   check=True, cwd=str(dest))
    return dict(tag=tag, exe=str(exe), executable_sha256=sha(exe), original_executable=meta.get('original_executable'),
                compile_seconds=round(time.time() - t0, 1))


def local(p):
    assert p.startswith(WS), p
    return DATA / p[len(WS):]


def run(job):
    rel, expected, exe = job
    path = M / rel
    assert sha(path) == expected, f'record {rel} differs from joined_records.json'
    rec = json.loads(path.read_text())
    src = rec['source'] if rec['source'] == 'ROOT' else str(local(rec['source']))
    target = OUT / 'regen' / Path(rel).with_suffix('')
    target.parent.mkdir(parents=True, exist_ok=True)
    cmd = [exe, str(DOMAIN), src, rec['first'], rec['stop'], rec['depth'], rec['cap'], str(target), *rec['params']]
    t0 = time.time()
    r = subprocess.run(list(map(str, cmd)), capture_output=True)
    dt = time.time() - t0
    res = dict(record=rel, tag=rec['tag'], rc=r.returncode, nodes=rec['nodes'], seconds=round(dt, 2),
               stored_elapsed=round(rec.get('elapsed', 0), 2))
    if r.returncode == 0:
        res['summary'] = r.stdout.decode().strip() == rec['summary']
        res['tsv'] = sha(target.with_suffix('.tsv')) == rec['report_sha256']
        res['bin'] = sha(target.with_suffix('.bin')) == rec['frontier_sha256']
    else:
        res['stderr'] = r.stderr.decode()[-500:]
    res['match'] = bool(r.returncode == 0 and res['summary'] and res['tsv'] and res['bin'])
    if res['match']:   # keep only the failures' outputs
        for ext in ('.tsv', '.bin'):
            target.with_suffix(ext).unlink()
    return res


jr = json.loads((FOREST / 'continuation' / 'joined_records.json').read_text())
prefix = 'third/' if a.forest == 'E3' else ''
allrels = {rel: h for rel, h in jr}
if a.all:
    pick = list(allrels)
elif a.record:
    pick = a.record
else:
    rng = random.Random(a.seed)
    rels = sorted(allrels)
    root = [r for r in rels if r.startswith(prefix + 'root/')]
    pick = sorted(set(rng.sample(rels, a.sample)) | set(root))
tags = sorted({json.loads((M / r).read_text())['tag'] for r in pick})
builds = {t: build(t) for t in tags}
print(json.dumps(dict(forest=a.forest, records=len(pick), compiler=a.compiler,
                      builds={t: {k: v for k, v in b.items() if k != 'exe'} for t, b in builds.items()})), flush=True)
t0 = time.time()
res = []
with open(OUT / 'records.jsonl', 'w') as log, ThreadPoolExecutor(a.jobs) as pool:
    for r in pool.map(run, [(rel, allrels[rel], builds[json.loads((M / rel).read_text())['tag']]['exe'])
                            for rel in sorted(pick)]):
        res.append(r)
        log.write(json.dumps(r) + '\n')
        log.flush()
summ = dict(forest=a.forest, compiler=a.compiler, records=len(res), matched=sum(r['match'] for r in res),
            nodes=sum(r['nodes'] for r in res), seconds=round(sum(r['seconds'] for r in res), 1),
            stored_elapsed=round(sum(r['stored_elapsed'] for r in res), 1), wall_seconds=round(time.time() - t0, 1),
            mismatches=[r['record'] for r in res if not r['match']],
            builds={t: {k: v for k, v in b.items() if k != 'exe'} for t, b in builds.items()})
(OUT / 'summary.json').write_text(json.dumps(summ, indent=1) + '\n')
print(json.dumps({k: v for k, v in summ.items() if k != 'builds'}), flush=True)
sys.exit(0 if summ['matched'] == summ['records'] else 1)
