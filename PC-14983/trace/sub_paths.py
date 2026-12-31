#!/usr/bin/env python3
"""Replace the absolute path of the run's container working directory by the placeholder <run> in every string value
of a redacted Claude Code session file (V2_PUBLISH_ADDENDUM_PC14983 decision 8: no container paths in the package).

  python3 -I sub_paths.py <in.jsonl.gz> <out.jsonl.gz> <counts.json>

Every record is parsed, every string value (not the keys) has OLD (the container working directory) replaced by '<run>', and the
record is written again as JSON; nothing else changes. Prints and writes the number of replacements."""
import gzip, json, sys
src, dst, cnt_path = sys.argv[1:4]
OLD = '/' + 'workspace'
n = {'records': 0, 'records_changed': 0, 'replacements': 0}


def sub(x):
    if isinstance(x, str):
        k = x.count(OLD)
        if k:
            n['replacements'] += k
            return x.replace(OLD, '<run>')
        return x
    if isinstance(x, list):
        return [sub(v) for v in x]
    if isinstance(x, dict):
        return {k: sub(v) for k, v in x.items()}
    return x


with gzip.open(src, 'rt', encoding='utf-8') as f, gzip.open(dst, 'wt', encoding='utf-8') as out:
    for line in f:
        d = json.loads(line)
        n['records'] += 1
        before = n['replacements']
        d = sub(d)
        n['records_changed'] += n['replacements'] > before
        out.write(json.dumps(d, ensure_ascii=False) + '\n')
json.dump(n, open(cnt_path, 'w'), indent=1)
print(json.dumps(n))
