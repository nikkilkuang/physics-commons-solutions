#!/usr/bin/env python3
"""Unpack the reflection-chart inputs of these materials into a work copy, and check them.

Written for this submission (not by the run).

  python3 -I unpack_chart_inputs.py --materials <materials folder> --root <work copy>

The chart input files (tube_300/input.txt and packets.txt, and physical_charges.txt where the run had one) of the
reflection charts outside the *_all_cert folders are shipped as one xz-compressed tar archive, split into parts:
<materials>/records/reflection_inputs.tar.xz.part00, part01, ... Their sha256, the sha256 of the joined archive and
of every unpacked file are in <materials>/records/reflection_inputs.sha256. This script checks the parts and the
joined archive, then checks every member against that list and against run_files.sha256.gz (the sha256 of every
file of the run's solution/ folder) before it is written under <work copy>. Exit code 0 only if all checks pass.
"""
import argparse, gzip, hashlib, io, lzma, sys, tarfile
from pathlib import Path, PurePosixPath

ap = argparse.ArgumentParser()
ap.add_argument('--materials', required=True, type=Path)
ap.add_argument('--root', required=True, type=Path)
a = ap.parse_args()
M, W = a.materials.resolve(), a.root.resolve()
R = M / 'records'
run = {}
with gzip.open(M / 'run_files.sha256.gz', 'rt', encoding='utf-8') as f:
    for line in f:
        h, p = line.rstrip('\n').split('  ', 1)
        run[p] = h
parts, whole, files = {}, None, {}
for line in (R / 'reflection_inputs.sha256').read_text(encoding='utf-8').splitlines():
    h, p = line.split('  ', 1)
    if p.startswith('reflection_inputs.tar.xz.part'):
        parts[p] = h
    elif p == 'reflection_inputs.tar.xz':
        whole = h
    else:
        files[p] = h
bad = []
found = sorted(q.name for q in R.glob('reflection_inputs.tar.xz.part*'))
if found != sorted(parts):
    bad.append(('parts', found, sorted(parts)))
blob = b''
for p in sorted(parts):
    b = (R / p).read_bytes() if (R / p).exists() else b''
    if hashlib.sha256(b).hexdigest() != parts[p]:
        bad.append(('part digest', p))
    blob += b
if not bad and hashlib.sha256(blob).hexdigest() != whole:
    bad.append(('archive digest',))
n = 0
if not bad:
    seen = set()
    with tarfile.open(fileobj=io.BytesIO(lzma.decompress(blob))) as tar:
        for m in tar:
            p = PurePosixPath(m.name)
            if not m.isfile() or p.is_absolute() or '..' in p.parts or p.parts[:3] != ('solution', 'data', 'pivot_charts'):
                bad.append(('member', m.name))
                continue
            b = tar.extractfile(m).read()
            h = hashlib.sha256(b).hexdigest()
            if h != files.get(m.name) or h != run.get(m.name):
                bad.append(('digest', m.name))
                continue
            dst = W / m.name
            if dst.exists() and dst.read_bytes() != b:
                bad.append(('exists', m.name))
                continue
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(b)
            seen.add(m.name)
            n += 1
    if seen != set(files):
        bad.append(('missing members', sorted(set(files) - seen)[:5]))
print(f'unpacked {n} chart input files from {len(parts)} parts; {len(bad)} problems')
for b in bad[:20]:
    print('PROBLEM', *b)
sys.exit(1 if bad else 0)
