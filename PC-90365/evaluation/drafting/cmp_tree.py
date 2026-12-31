#!/usr/bin/env python3
"""Compare git blob hashes of the local task package with saved GitHub tree listings (no network).
  python3 -I cmp_tree.py <pkg dir> <out json> <tree.json>...
"""
import hashlib, json, os, sys
pkg, out, trees = sys.argv[1], sys.argv[2], sys.argv[3:]
local = {}
for root, dirs, files in os.walk(pkg):
    dirs[:] = [d for d in dirs if d not in ('__pycache__',)]
    for f in files:
        p = os.path.join(root, f)
        rel = os.path.relpath(p, pkg)
        b = open(p, 'rb').read()
        local[rel] = hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest()
res = {'local_files': len(local)}
for t in trees:
    d = json.load(open(t))
    pre = 'tasks/l1-trigger-anomaly/'
    rem = {e['path'][len(pre):]: e['sha'] for e in d['tree'] if e['path'].startswith(pre) and e['type'] == 'blob'}
    same = sorted(k for k in rem if local.get(k) == rem[k])
    diff = sorted(k for k in rem if k in local and local[k] != rem[k])
    only_remote = sorted(k for k in rem if k not in local)
    only_local = sorted(k for k in local if k not in rem)
    res[d['sha']] = {'remote_blobs': len(rem), 'identical': len(same), 'different': diff, 'only_remote': only_remote, 'only_local': only_local}
json.dump(res, open(out, 'w'), indent=1)
print(json.dumps(res, indent=1)[:4000])
