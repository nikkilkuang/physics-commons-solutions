#!/usr/bin/env python3
"""Unpack the record archives of these materials into a work copy, and check every file against the run's hash list.

Written for this submission (not by the run).

  python3 -I unpack_records.py --materials <materials folder> --root <work copy>

<work copy> must already contain a copy of <materials>/solution (verify.sh and replay.sh make it). Every member of
<materials>/records/*.tar.gz is checked against run_files.sha256.gz (the sha256 of every file of the run's solution/
folder) before it is written under <work copy>. Then every file of <work copy>/solution is checked against the same
list: all must match except the text files edited for this submission (listed in EDITS.md), which must differ.
Exit code 0 only if all checks pass.
"""
import argparse, gzip, hashlib, sys, tarfile
from pathlib import Path, PurePosixPath

EDITED = {'solution/solution.md', 'solution/literature.md', 'solution/absolute_comparison.md',
          'solution/higher_comparisons.md', 'solution/local_stabilizers.md', 'solution/planes.md',
          'solution/hermitian_charts.md'}

ap = argparse.ArgumentParser()
ap.add_argument('--materials', required=True, type=Path)
ap.add_argument('--root', required=True, type=Path)
a = ap.parse_args()
M, W = a.materials.resolve(), a.root.resolve()
want = {}
with gzip.open(M / 'run_files.sha256.gz', 'rt', encoding='utf-8') as f:
    for line in f:
        h, p = line.rstrip('\n').split('  ', 1)
        want[p] = h
bad = []
n_arch = 0
for arch in sorted((M / 'records').glob('*.tar.gz')):
    with tarfile.open(arch) as tar:
        for m in tar:
            p = PurePosixPath(m.name)
            if not m.isfile() or p.is_absolute() or '..' in p.parts or p.parts[0] != 'solution':
                bad.append(('member', arch.name, m.name))
                continue
            b = tar.extractfile(m).read()
            if hashlib.sha256(b).hexdigest() != want.get(m.name):
                bad.append(('digest', arch.name, m.name))
                continue
            dst = W / m.name
            if dst.exists() and dst.read_bytes() != b:
                bad.append(('exists', arch.name, m.name))
                continue
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(b)
            n_arch += 1
same = edited = 0
for q in sorted((W / 'solution').rglob('*')):
    if not q.is_file() or '__pycache__' in q.parts:
        continue
    r = q.relative_to(W).as_posix()
    h = hashlib.sha256(q.read_bytes()).hexdigest()
    if r in EDITED:
        edited += h != want.get(r)
        if h == want.get(r):
            bad.append(('not edited', r))
    elif h == want.get(r):
        same += 1
    else:
        bad.append(('differs' if r in want else 'not in run', r))
print(f'unpacked {n_arch} files; {same} files identical to the run, {edited} edited text files; {len(bad)} problems')
for b in bad[:20]:
    print('PROBLEM', *b)
sys.exit(1 if bad or edited != len(EDITED) else 0)
