#!/usr/bin/env python3
"""Make the coordinator-redacted stream-json record readable by runner/pctrace_prep.py.

  python3 -I pre_prep.py <redacted.jsonl.gz> <out.jsonl.gz> <counts.json>

pctrace_prep.py expects the field "message" to be an object (or absent). One record of the PC-5854 run, a system record of
subtype permission_denied, carries the denial text as a string in "message", and pctrace_prep.py stops there. This script
moves such a string to the field "denial_message"; every other record is copied unchanged (re-serialized as JSON).
pc_trace.py drops system records of this subtype in any case (it keeps only the init and compaction records of type system).
"""
import gzip, json, sys
from collections import Counter

src, dst, cnt_path = sys.argv[1:4]
cnt = Counter()
with gzip.open(src, 'rt', encoding='utf-8') as f, gzip.open(dst, 'wt', encoding='utf-8') as out:
    for line in f:
        d = json.loads(line)
        cnt['records'] += 1
        if isinstance(d.get('message'), str):
            d['denial_message'] = d.pop('message')
            cnt['message_string_moved:%s:%s' % (d.get('type'), d.get('subtype'))] += 1
        out.write(json.dumps(d, ensure_ascii=False) + '\n')
json.dump(dict(cnt), open(cnt_path, 'w'), indent=1)
print(json.dumps(dict(cnt)))
