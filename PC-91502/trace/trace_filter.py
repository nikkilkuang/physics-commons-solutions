#!/usr/bin/env python3
"""Keep the conversation records of a prepared Claude Code session file (output of runner/pctrace_prep.py).

  python3 -I trace_filter.py <prep.jsonl> <out.jsonl> <counts.json>

The source is a Claude Code session transcript, not a stream-json export. Besides the conversation (records of type
user, assistant, system) it holds internal records of the program: copies of the API requests (api-request*,
the system prompt and tool listings in api-request-shape), call-started copies of tool calls, routing, cost and
queue records, and attachments (environment, listings, reminders, status lines). pc_trace.py would turn these
into thousands of notes that repeat the conversation. This script keeps:
  - every record of type user, assistant and system, unchanged;
  - attachments of type queued_command (notifications of finished background commands, Monitor events and
    finished subagents, which the harness delivered to the agent), as {"timestamp", "role": "system", "text"},
    so that pc_trace.py writes each as one system note with the notification text.
Everything else is dropped and counted. It also counts the cut markers of pctrace_prep.py in the kept records.
"""
import json, re, sys
from collections import Counter

src, dst, cnt_path = sys.argv[1:4]
MARK = re.compile(r'\n\[\.\.\. (\d+) characters cut\]\n')
cnt, cuts = Counter(), Counter()


def count_cuts(x, where):
    if isinstance(x, str):
        for m in MARK.finditer(x):
            kept = len(x) - len(m.group(0))
            kind = 'input' if where == 'input' else ('table' if kept == 400 else 'output')
            cuts[kind + 's_cut'] += 1
            cuts[kind + '_chars_cut'] += int(m.group(1))
    elif isinstance(x, list):
        for v in x:
            count_cuts(v, where)
    elif isinstance(x, dict):
        for v in x.values():
            count_cuts(v, where)


with open(src, encoding='utf-8') as f, open(dst, 'w', encoding='utf-8') as out:
    for line in f:
        d = json.loads(line)
        t = d.get('type')
        if t in ('user', 'assistant', 'system'):
            c = (d.get('message') or {}).get('content')
            if isinstance(c, list):
                for b in c:
                    if isinstance(b, dict) and b.get('type') == 'tool_result':
                        count_cuts(b.get('content'), 'output')
                    elif isinstance(b, dict) and b.get('type') == 'tool_use':
                        count_cuts(b.get('input'), 'input')
            out.write(line if line.endswith('\n') else line + '\n')
            cnt['kept:' + t + (':' + d['subtype'] if t == 'system' and d.get('subtype') else '')] += 1
        elif t == 'attachment' and (d.get('attachment') or {}).get('type') == 'queued_command':
            p = d['attachment'].get('prompt')
            p = p if isinstance(p, str) else json.dumps(p, ensure_ascii=False)
            out.write(json.dumps({'timestamp': d.get('timestamp'), 'role': 'system', 'text': p}, ensure_ascii=False) + '\n')
            cnt['kept:attachment:queued_command'] += 1
        elif t == 'attachment':
            cnt['dropped:attachment:' + str((d.get('attachment') or {}).get('type'))] += 1
        else:
            cnt['dropped:' + str(t)] += 1
res = {'records': dict(sorted(cnt.items())), 'cuts_in_kept_records': dict(sorted(cuts.items()))}
json.dump(res, open(cnt_path, 'w'), indent=1)
print(json.dumps(res, indent=1))
