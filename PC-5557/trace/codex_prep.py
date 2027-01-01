#!/usr/bin/env python3
"""Prepare a window of a redacted Codex `exec --json` stream for the site's pc_trace.py convert.

  python3 -I codex_prep.py <redacted.jsonl.gz> <out.jsonl> [--from N] [--to N]
                           [--max-output-chars 1000] [--max-table-chars 400] [--max-input-chars 2000]

- The window is selected by item index: N counts the `item.completed` lines of the stream from 0, in stream order
  (the order in which items finished). `item.started` lines inside the window are dropped (pc_trace.py ignores them
  anyway); stream-level lines (thread.started, turn.started, turn.completed, error) outside the window are dropped.
- Command outputs (`aggregated_output`) longer than N characters are cut to their first and last N/2 characters,
  marked "[... k characters cut]"; outputs that are mostly numbers (tables: over half of the non-space characters are
  digits or . - + e , [ ] ( ) | : /) are cut to M instead. Command strings (`command`) and file-change bodies longer
  than K characters are cut the same way. Agent messages are never cut.
- Agent messages get "role": "assistant", so that pc_trace.py writes them as assistant messages (without it, it writes
  them as notes). Nothing else is changed.
Prints counts as JSON. Same cutting rule as runner/pctrace_prep.py (written for Claude Code streams).
Added for PC-91517: --drop-hook-trust drops the harness's `--dangerously-bypass-hook-trust` warning items (stream-level
error items); --strip-workspace removes the container path prefix: "/workspace/" -> "" and then "/workspace" -> "."
in every string of every kept item, before the cuts.
"""
import argparse, gzip, json, re
from collections import Counter

ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('dst')
ap.add_argument('--from', dest='i0', type=int, default=0)
ap.add_argument('--to', dest='i1', type=int, default=10**12)
ap.add_argument('--max-output-chars', type=int)
ap.add_argument('--max-table-chars', type=int)
ap.add_argument('--max-input-chars', type=int)
ap.add_argument('--keep-stream-errors', action='store_true', help='keep stream-level error lines (e.g. reconnects)')
ap.add_argument('--drop-hook-trust', action='store_true')
ap.add_argument('--strip-workspace', action='store_true')
ap.add_argument('--redact-xinfo', action='store_true', help='replace Incapsula xinfo= request-trace values by <redacted>')
a = ap.parse_args()

XINFO = re.compile(r'(?<=xinfo=)[^&"\s\\<]+')   # stops at a quote or backslash, so the JSON line stays valid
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
    return x


def strip_ws(x, cnt):
    if isinstance(x, str):
        k = x.count('/workspace')
        if k:
            cnt['workspace_paths_stripped'] += k
            x = x.replace('/workspace/', '').replace('/workspace', '.')
        return x
    if isinstance(x, list):
        return [strip_ws(y, cnt) for y in x]
    if isinstance(x, dict):
        return {key: strip_ws(v, cnt) for key, v in x.items()}
    return x


cnt = Counter()
n = -1
first = last = None
with gzip.open(a.src, 'rt', encoding='utf-8') as f, open(a.dst, 'w', encoding='utf-8') as out:
    for line in f:
        if a.redact_xinfo:
            line, k = XINFO.subn('<redacted>', line)
            cnt['xinfo_redacted'] += k
        d = json.loads(line)
        if d.get('type') == 'error' and a.keep_stream_errors:
            cnt['stream_error_kept'] += 1
            out.write(json.dumps(d, ensure_ascii=False) + '\n')
            continue
        if d.get('type') != 'item.completed':
            cnt['other_lines_dropped' if d.get('type') != 'item.started' else 'item_started_dropped'] += 1
            continue
        n += 1
        if not a.i0 <= n <= a.i1:
            cnt['outside_window_dropped'] += 1
            continue
        it = d['item']
        t = it.get('type')
        if a.drop_hook_trust and t == 'error' and 'dangerously-bypass-hook-trust' in (it.get('message') or ''):
            cnt['hook_trust_warnings_dropped'] += 1
            continue
        if a.strip_workspace:
            it = d['item'] = strip_ws(it, cnt)
        cnt['kept_' + str(t)] += 1
        if t == 'command_execution':
            it['aggregated_output'] = cut(it.get('aggregated_output'), cnt, a.max_output_chars, 'output')
            it['command'] = cut(it.get('command'), cnt, a.max_input_chars, 'input')
        elif t == 'file_change':
            for c in it.get('changes') or []:
                for k in ('diff', 'content', 'unified_diff', 'patch'):
                    if k in c:
                        c[k] = cut(c[k], cnt, a.max_input_chars, 'file_change')
        elif t == 'agent_message':
            it['role'] = 'assistant'
        first = first or it.get('id')
        last = it.get('id')
        out.write(json.dumps(d, ensure_ascii=False) + '\n')
        cnt['kept'] += 1
cnt['completed_items_in_stream'] = n + 1
print(json.dumps(dict(cnt, first_item=first, last_item=last), sort_keys=True))
