"""Host, stdlib only. Build a complete submission directory for check.py by COPYING (not linking) files, and write its manifest
like the task's make_manifest.py (SHA-256 of every file except manifest.json; json.dump indent=1). The manifest is the agent's,
with its three open fields filled in: test_evaluations, statement.signed_by, statement.date.

  python3 -I build_check_dir.py OUT MANIFEST_SRC SIGNED_BY DATE 'dst=src' ... [--notes-from MANIFEST]   (notes copied from MANIFEST)
"""
import hashlib, json, os, shutil, sys
args = sys.argv[1:]; notes_from = None
if '--notes-from' in args: i = args.index('--notes-from'); notes_from = args[i + 1]; del args[i:i + 2]
out, src, signed_by, date, pairs = args[0], args[1], args[2], args[3], [a.split('=', 1) for a in args[4:]]
assert not os.path.exists(out), out
for dst, s in pairs:
    os.makedirs(os.path.dirname(os.path.join(out, dst)), exist_ok=True); shutil.copyfile(s, os.path.join(out, dst))
m = json.load(open(src))
assert m['test_evaluations'] is None and m['statement']['signed_by'] is None and m['statement']['date'] is None
m['test_evaluations'] = 1
m['statement']['signed_by'] = signed_by
m['statement']['date'] = date
if notes_from: m['notes'] = json.load(open(notes_from))['notes']
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        while c := f.read(1 << 20): h.update(c)
    return h.hexdigest()
files = sorted(os.path.relpath(os.path.join(d, f), out) for d, _, fs in os.walk(out) for f in fs)
m['files'] = {f: sha(os.path.join(out, f)) for f in files if f != 'manifest.json'}
json.dump(m, open(os.path.join(out, 'manifest.json'), 'w'), indent=1)
print(out, len(m['files']), 'files listed; manifest sha256', sha(os.path.join(out, 'manifest.json')))
