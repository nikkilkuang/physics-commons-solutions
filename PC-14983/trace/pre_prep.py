#!/usr/bin/env python3
"""Drop the runner prompt from the redacted session file of the PC-14983 v2 run, before runner/pctrace_prep.py.

  python3 -I pre_prep.py <redacted.jsonl.gz> <out.jsonl.gz> <counts.json>

The Claude Code session file (unlike a stream-json export) contains the task prompt of the runner as its first user
message. The prompt is not published (V2_PUBLISH_ADDENDUM_PC14983, decision 8). This script drops every user record whose
content is the prompt (a string beginning with PROMPT_START); every other record is copied unchanged (re-serialized as
JSON). It asserts that exactly one record is dropped.
"""
import gzip, json, sys
from collections import Counter

PROMPT_START = 'You are a research agent working alone, with no human help during the run'
src, dst, cnt_path = sys.argv[1:4]
cnt = Counter()
with gzip.open(src, 'rt', encoding='utf-8') as f, gzip.open(dst, 'wt', encoding='utf-8') as out:
    for line in f:
        d = json.loads(line)
        cnt['records'] += 1
        c = (d.get('message') or {}).get('content') if isinstance(d.get('message'), dict) else None
        if isinstance(c, list) and len(c) == 1 and isinstance(c[0], dict) and c[0].get('type') == 'text':
            c = c[0].get('text')
        if d.get('type') == 'user' and isinstance(c, str) and c.startswith(PROMPT_START):
            cnt['runner_prompt_dropped'] += 1
            cnt['runner_prompt_chars'] += len(c)
            continue
        out.write(json.dumps(d, ensure_ascii=False) + '\n')
assert cnt['runner_prompt_dropped'] == 1, dict(cnt)
json.dump(dict(cnt), open(cnt_path, 'w'), indent=1)
print(json.dumps(dict(cnt)))
