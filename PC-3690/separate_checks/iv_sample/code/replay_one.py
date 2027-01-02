"""Replay one marked record (instrumented build), keep outputs, report which artefact differs.
usage: replay_one.py SRC_DATA CLEAN FOREST REL OUTDIR"""
import sys, json, subprocess, hashlib, time
from pathlib import Path
SRC, CLEAN, FOREST, REL, OD = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4], Path(sys.argv[5])
BUILD = CLEAN.parent / 'build'
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
recp = SRC / 'marked_tree' / REL; rec = json.loads(recp.read_text())
src = rec['source']
src = src if src == 'ROOT' else str(CLEAN / 'solution' / 'data' / src[len('/workspace/solution/data/'):])
out = OD / 'rec'
cmd = [sys.argv[6] if len(sys.argv) > 6 else str(BUILD / rec['tag'] / 'tree_iv'), str(CLEAN / 'solution/data/pivot_charts/14_0_0_least'), src, rec['first'], rec['stop'],
       rec['depth'], rec['cap'], str(out), *rec['params']]
t0 = time.time(); r = subprocess.run(list(map(str, cmd)), capture_output=True, env={'PATH': '/usr/bin:/bin'}, cwd=str(CLEAN))
print('rc', r.returncode, 'sec', round(time.time() - t0, 1))
print('summary same', r.stdout.decode().strip() == rec['summary'])
print(' mine  :', r.stdout.decode().strip()[:400]); print(' stored:', rec['summary'][:400])
for ext in ('.tsv', '.bin'):
    a, b = out.with_suffix(ext), recp.with_suffix(ext)
    print(ext, 'same', a.read_bytes() == b.read_bytes(), len(a.read_bytes()), len(b.read_bytes()))
print('stored tsv sha ok', sha(recp.with_suffix('.tsv')) == rec['report_sha256'], 'bin sha ok', sha(recp.with_suffix('.bin')) == rec['frontier_sha256'])
print('record', {k: rec[k] for k in rec if k not in ('summary',)})
