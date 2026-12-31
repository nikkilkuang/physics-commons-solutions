"""Host, stdlib only: compare manifest.json file hashes with the files on disk (both directions).  python3 -I verify_manifest.py SUBDIR"""
import hashlib, json, os, sys
root = sys.argv[1]
m = json.load(open(os.path.join(root, 'manifest.json')))
disk = sorted(os.path.relpath(os.path.join(d, f), root) for d, _, fs in os.walk(root) for f in fs if f != 'manifest.json' or d != root)
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        while c := f.read(1 << 20): h.update(c)
    return h.hexdigest()
bad = 0
for f in disk:
    if f not in m['files']: print('NOT IN MANIFEST', f); bad += 1; continue
    ok = sha(os.path.join(root, f)) == m['files'][f]; bad += not ok
    print('ok ' if ok else 'BAD', f)
for f in m['files']:
    if f not in disk: print('MISSING ON DISK', f); bad += 1
links = [os.path.join(d, x) for d, ds, fs in os.walk(root) for x in ds + fs if os.path.islink(os.path.join(d, x))]
print(len(disk), 'files on disk,', len(m['files']), 'in manifest,', bad, 'problems,', len(links), 'links')
