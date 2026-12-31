"""Host, stdlib only. Builds a submission directory for check.py from hard links and writes its manifest like the task's make_manifest.py
(SHA-256 of every file except manifest.json, json indent 1). The manifest is the agent's, with the three fields that the agent left open filled in:
test_evaluations, statement.signed_by, statement.date (and, for new trainings, notes).
python3 -I build_dir.py OUT MANIFEST_SRC 'dst=src' ... [--notes TEXT]"""
import hashlib, json, os, sys
args = sys.argv[1:]; notes = None
if '--notes' in args: i = args.index('--notes'); notes = args[i + 1]; del args[i:i + 2]
out, src, pairs = args[0], args[1], [a.split('=', 1) for a in args[2:]]
assert not os.path.exists(out), out
for dst, s in pairs:
    os.makedirs(os.path.dirname(os.path.join(out, dst)), exist_ok=True); os.link(s, os.path.join(out, dst))
m = json.load(open(src))
m['test_evaluations'] = 1
m['statement']['signed_by'] = 'offline agent run runs_hx/cms-hh4b (AI agent); field filled in by the coordinator evaluator, the agent left it open'
m['statement']['date'] = '2026-12-30'
if notes is not None: m['notes'] = notes
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        while c := f.read(1 << 20): h.update(c)
    return h.hexdigest()
files = sorted(os.path.relpath(os.path.join(d, f), out) for d, _, fs in os.walk(out) for f in fs)
m['files'] = {f: sha(os.path.join(out, f)) for f in files if f != 'manifest.json'}
json.dump(m, open(os.path.join(out, 'manifest.json'), 'w'), indent=1)
print(out, len(m['files']), 'files listed; manifest sha256', sha(os.path.join(out, 'manifest.json')))
