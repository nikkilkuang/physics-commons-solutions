#!/usr/bin/env python3
"""Prepare a redacted Claude Code stream-json trace for the site's pc_trace.py convert.

  python3 -I pctrace_prep.py <redacted.jsonl.gz> <out.jsonl> [--main-only] [--from 2026-12-23T11:47:53Z --to 2026-12-23T12:49:18Z] [--max-output-chars N] [--max-table-chars M] [--max-input-chars K]

- drops tool_progress heartbeat events (pc_trace.py would read them as tool calls);
- marks subagent events (parent_tool_use_id set) with isSidechain, so pc_trace.py labels them "subagent";
- optionally keeps only main-agent events and/or a time window (by the event timestamp);
- optionally cuts tool outputs longer than N characters to their first and last N/2 characters (marked "[... k characters cut]"),
  and outputs that are mostly numbers (tables: over half of the non-space characters are digits or . - + e , [ ] ( ) | : /) to M;
- optionally cuts string fields of tool inputs (commands, code) longer than K characters the same way;
  messages and reasoning are never cut.
Prints counts as JSON.
"""
import argparse, gzip, json
from collections import Counter

ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('dst')
ap.add_argument('--main-only', action='store_true')
ap.add_argument('--from', dest='t0'); ap.add_argument('--to', dest='t1')
ap.add_argument('--max-output-chars', type=int)
ap.add_argument('--max-table-chars', type=int)
ap.add_argument('--max-input-chars', type=int)
a = ap.parse_args()


TABLE = set('0123456789.-+eE,[]()|:/')


def table(s):
    s = ''.join(s.split())
    return bool(s) and sum(ch in TABLE for ch in s) > len(s) / 2


def cut(x, cnt, n, what):
    if isinstance(x, str):
        if what == 'output' and a.max_table_chars and table(x):
            n, what = a.max_table_chars, 'table'
        if n and len(x) > n:
            cnt[what + 's_cut'] += 1
            cnt[what + '_chars_cut'] += len(x) - n
            return x[:n // 2] + f"\n[... {len(x) - n} characters cut]\n" + x[len(x) - n // 2:]
        return x
    if isinstance(x, list):
        return [cut(v, cnt, n, what) for v in x]
    if isinstance(x, dict):
        return {k: cut(v, cnt, n, what) for k, v in x.items()}
    return x


cnt = Counter()
with gzip.open(a.src, 'rt') as f, open(a.dst, 'w') as out:
    for line in f:
        d = json.loads(line)
        if d.get('type') == 'tool_progress':
            cnt['tool_progress_dropped'] += 1
            continue
        sub = d.get('parent_tool_use_id') is not None
        if sub and a.main_only:
            cnt['subagent_dropped'] += 1
            continue
        t = (d.get('timestamp') or '')[:19] + 'Z' if d.get('timestamp') else None
        if (a.t0 or a.t1) and (t is None or (a.t0 and t < a.t0) or (a.t1 and t > a.t1)):
            cnt['outside_window_dropped'] += 1
            continue
        m = d.get('message')   # PC-91175: one system record (permission_denied) has a string here
        if isinstance(m, dict) and isinstance(m.get('content'), list):
            for b in d['message']['content']:
                if isinstance(b, dict) and b.get('type') == 'tool_result':
                    b['content'] = cut(b.get('content'), cnt, a.max_output_chars, 'output')
                elif isinstance(b, dict) and b.get('type') == 'tool_use' and a.max_input_chars:
                    b['input'] = cut(b.get('input'), cnt, a.max_input_chars, 'input')
        if sub:
            d['isSidechain'] = True
            cnt['subagent_marked'] += 1
        out.write(json.dumps(d, ensure_ascii=False) + '\n')
        cnt['kept'] += 1
print(json.dumps(dict(cnt), sort_keys=True))
