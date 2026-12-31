#!/usr/bin/env python3
"""Prepare the redacted session file of the PC-13306 v2 run before runner/pctrace_prep.py (main session only).

  python3 -I pre_prep.py <redacted.jsonl.gz> <out.jsonl.gz> <counts.json>

1. Drop the runner prompt: the first user message of the Claude Code session file is the task prompt of the runner,
   which is not published. Every user record whose content is a string beginning with PROMPT_START is dropped
   (asserted: exactly one). Same rule as in the PC-14983 and PC-91502 packages.
2. Remove the runner's process command line from tool outputs. At 16:37:01Z the agent ran `pgrep -af ...` to check that
   no simulation was running; the output listed the runner's own process, whose command line is
   `claude -p <the whole runner prompt> <runner options>`. In every string value of every record, each line that
   contains CMD_MARK is cut after the process id and replaced by REPL (asserted: at least one line, all in one tool
   result). The pctrace_prep cut (1000 characters) would otherwise keep the last 500 characters of that line.
3. Remove the verbatim copy of the runner prompt from the compaction summaries. Each of the four compaction summaries of
   the session (14:56Z, 16:33Z, 17:12Z, 18:23Z) has a section "## 6. All user messages" that copies the opening message
   (the runner prompt) "with constraints verbatim" (7,000-8,000 characters). The body of that section, up to the next
   heading "## 7", is replaced by SEC6_REPL (asserted: exactly four summaries, and afterwards PROMPT_START occurs in no
   user, assistant or system record). The rest of each summary is kept.
Every other record is copied unchanged (re-serialized as JSON).
"""
import gzip, json, re, sys
from collections import Counter

PROMPT_START = 'You are a research agent working alone, with no human help during the run'
CMD_MARK = 'claude -p ' + PROMPT_START[:30]
REPL = '[command line of the runner process removed: it holds the runner prompt and the runner options]'
SEC6 = '## 6. All user messages'
SEC6_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: it copies the runner '
             'prompt, which is not published ({n:,} characters removed).]\n\n')
LINE = re.compile(r'^(\s*\d+\s+)?(.*?)' + re.escape(CMD_MARK) + r'[^\n]*', re.M)
src, dst, cnt_path = sys.argv[1:4]
cnt = Counter()
changed_records = []


def scrub_summary(x):
    if isinstance(x, str):
        if SEC6 in x and PROMPT_START in x:
            i = x.index(SEC6) + len(SEC6)
            j = x.index('\n## 7', i)
            cnt['summary_sections_removed'] += 1
            cnt['summary_chars_removed'] += j - i
            return x[:i] + SEC6_REPL.format(n=j - i) + x[j:].lstrip('\n')
        return x
    if isinstance(x, list):
        return [scrub_summary(v) for v in x]
    if isinstance(x, dict):
        return {k: scrub_summary(v) for k, v in x.items()}
    return x


def scrub(x):
    if isinstance(x, str):
        if CMD_MARK in x:
            y, k = LINE.subn(lambda m: (m.group(1) or '') + REPL, x)
            cnt['cmdline_lines_removed'] += k
            cnt['cmdline_chars_removed'] += len(x) - len(y)
            return y
        return x
    if isinstance(x, list):
        return [scrub(v) for v in x]
    if isinstance(x, dict):
        return {k: scrub(v) for k, v in x.items()}
    return x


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
        if d.get('type') == 'user' and d.get('isCompactSummary') and PROMPT_START in line:
            before = cnt['summary_sections_removed']
            d = scrub_summary(d)
            assert cnt['summary_sections_removed'] == before + 1, d.get('timestamp')
            line = json.dumps(d, ensure_ascii=False)
            cnt['summaries'] += 1
        if d.get('type') in ('user', 'assistant', 'system'):
            assert PROMPT_START not in line or CMD_MARK in line, (d.get('type'), d.get('timestamp'))
        if CMD_MARK in line:
            before = cnt['cmdline_lines_removed']
            d = scrub(d)
            assert cnt['cmdline_lines_removed'] > before and CMD_MARK not in json.dumps(d, ensure_ascii=False)
            changed_records.append({'type': d.get('type'), 'timestamp': d.get('timestamp')})
        out.write(json.dumps(d, ensure_ascii=False) + '\n')
assert cnt['runner_prompt_dropped'] == 1, dict(cnt)
assert cnt['summaries'] == 4 and cnt['summary_sections_removed'] == 4, dict(cnt)
# the command line occurs in the prompt-carrying internal records (queue-operation, api-request-blob, last-prompt) only as
# the prompt itself, not as a command line; as a command line only in the one tool result of 16:37:01Z
conv = [r for r in changed_records if r['type'] in ('user', 'assistant', 'system')]
assert len(conv) == 1 and conv[0]['timestamp'].startswith('2026-12-31T16:37:01'), changed_records
res = dict(cnt)
res['cmdline_records'] = changed_records
json.dump(res, open(cnt_path, 'w'), indent=1)
print(json.dumps(res))
