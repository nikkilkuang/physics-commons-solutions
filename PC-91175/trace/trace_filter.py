#!/usr/bin/env python3
"""Keep the conversation records of a prepared Claude Code stream-json export (output of runner/pctrace_prep.py --main-only).

  python3 -I trace_filter.py <prep.jsonl> <out.jsonl> <counts.json>

The source is a Claude Code `stream-json` export (not a session transcript, as for the earlier traces filtered with
the trace_filter.py of PC-1680 v2). Besides the conversation (records of type user and assistant) it holds status
records of the program (type system: task_started, task_progress, task_updated, background_tasks_changed, status,
notification). pc_trace.py drops these, except the init line and the context compactions. The harness delivers the
completion of a background command or of a subagent to the agent; in the export this appears only as a system record
of subtype task_notification, which pc_trace.py would drop. This script keeps:
  - every record of type user and assistant, the init record and the compact_boundary records, unchanged, except
    that the system records get a "timestamp" field from their "written_at" field (pc_trace.py reads only the former);
  - the final result record, as {"timestamp", "role": "system", "text"}, with the fields in RESULT_KEYS (outcome, turns,
    durations, cost, token usage, subagent statistics); "provider" and "costBasis" are left out of the per-model usage.
    Not kept: "result" (a copy of the agent's last message, which is the event before it), the duplicate
    "model_usage_since_last_result", ids, latency counters and fast-mode flags;
  - every task_notification of the main agent (not those owned by a subagent, whose events are not included), as
    {"timestamp", "role": "system", "text"}, so that pc_trace.py writes it as one system note with its status, the
    id of the tool call that started the task, and the summary (for a subagent: its final report as delivered).
Everything else is dropped and counted. It also counts the cut markers of pctrace_prep.py in the kept records.
"""
import json, re, sys
from collections import Counter

src, dst, cnt_path = sys.argv[1:4]
MARK = re.compile(r'\n\[\.\.\. (\d+) characters cut\]\n')
cnt, cuts = Counter(), Counter()
RESULT_KEYS = ('subtype', 'is_error', 'stop_reason', 'terminal_reason', 'num_turns', 'duration_ms', 'duration_api_ms',
               'total_cost_usd', 'usage', 'modelUsage', 'subagent_stats', 'permission_denials', 'safety_stops')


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
        t, st = d.get('type'), d.get('subtype')
        if t in ('user', 'assistant'):
            c = (d.get('message') or {}).get('content')
            if isinstance(c, list):
                for b in c:
                    if isinstance(b, dict) and b.get('type') == 'tool_result':
                        count_cuts(b.get('content'), 'output')
                    elif isinstance(b, dict) and b.get('type') == 'tool_use':
                        count_cuts(b.get('input'), 'input')
            out.write(line if line.endswith('\n') else line + '\n')
            cnt['kept:' + t] += 1
        elif t == 'system' and st in ('init', 'compact_boundary'):
            if 'timestamp' not in d and d.get('written_at'):
                d['timestamp'] = d['written_at']
            out.write(json.dumps(d, ensure_ascii=False) + '\n')
            cnt[f'kept:{t}:{st}'] += 1
        elif t == 'result':
            keep = {k: d[k] for k in RESULT_KEYS if k in d}
            keep['modelUsage'] = {m: {k: v for k, v in u.items() if k not in ('provider', 'costBasis')}
                                  for m, u in (d.get('modelUsage') or {}).items()}
            # PC-91175: at the planned restart (2026-12-29 00:24Z) Claude Code wrote a result record without turns, whose cost is
            # the running total at that moment. Only the record with turns is the final one.
            label = ('final result record of the run: ' if d.get('num_turns') else
                     'result record without turns, written when the session was resumed (its cost is the running total so far): ')
            out.write(json.dumps({'timestamp': d.get('written_at'), 'role': 'system',
                                  'text': label + json.dumps(keep, ensure_ascii=False)}, ensure_ascii=False) + '\n')
            cnt['kept:result:' + str(st)] += 1
        elif t == 'system' and st == 'task_notification' and not d.get('owned_by_subagent'):
            txt = f"task notification ({d.get('status')}), tool call {d.get('tool_use_id')}: {d.get('summary') or ''}"
            out.write(json.dumps({'timestamp': d.get('written_at'), 'role': 'system', 'text': txt}, ensure_ascii=False) + '\n')
            cnt['kept:system:task_notification' + (':subagent_report' if d.get('report_message_uuids') else '')] += 1
        else:
            cnt[f'dropped:{t}:{st}' + (':owned_by_subagent' if d.get('owned_by_subagent') else '')] += 1
res = {'records': dict(sorted(cnt.items())), 'cuts_in_kept_records': dict(sorted(cuts.items()))}
json.dump(res, open(cnt_path, 'w'), indent=1)
print(json.dumps(res, indent=1))
