#!/usr/bin/env python3
"""Prepare the redacted session file of the main agent of the PC-4690 v3 run before runner/pctrace_prep.py.

  python3 -I pre_prep.py <redacted.jsonl.gz> <out.jsonl.gz> <counts.json>

1. Drop the runner prompt: the first user message of the Claude Code session file is the task prompt of the runner,
   which is not published. The user record whose content is a string beginning with the opening words of the prompt
   (PROMPT) is dropped (asserted: exactly one). Same rule as in the PC-13306, PC-14983 and PC-91502 packages.
2. Remove the verbatim copy of the runner prompt from the compaction summaries. Each of the three compaction summaries
   of the session (20:53Z, 21:14Z, 22:07Z) has a section "## 6. All user messages" that copies the opening message (the
   runner prompt, "verbatim essentials"). The body of that section, up to the next heading "## 7", is replaced by
   SEC6_REPL (asserted: exactly three summaries). The rest of each summary is kept.
3. Remove the text of the coordinator's note to the run. At 20:20:43Z the agent printed `prior/COORDINATOR_NOTE.md`,
   a note from us to the run (in the folder `prior/` with the earlier run's output, not published). In every string
   value, the text from the heading of the note (NOTE_START) to the end of its last sentence (NOTE_END) is replaced by
   NOTE_REPL (asserted: one record, the tool result of 20:20:43Z, and a span of 1,700-1,840 characters each time).
Afterwards PROMPT, NOTE_START and NOTE_MID (a phrase from the middle of the note) occur in no user, assistant or system
record (asserted). Every other record is copied unchanged (re-serialized as JSON).
So that this file does not contain the text of the prompt or of the note, each of these four phrases is recognised by
its length and the sha256 of its UTF-8 text (function find), not by the text itself; the search for it starts at its
first word(s), the first entry of its tuple.
"""
import gzip, hashlib, json, sys
from collections import Counter

PROMPT = ('You ', 73, 'e208916b5324dae28a066c0ec45dee5379f1fe9aa46e273fc40ca67d34ab8b48')   # (first word(s), length, sha256)
SEC6 = '## 6. All user messages'
SEC6_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: it copies the runner '
             'prompt, which is not published ({n:,} characters removed).]\n\n')
NOTE_START = ('# ', 39, 'c8bf37a6bd861af2fb287e84fb02a8e71283a4da19f348a327b19810c101b49f')
NOTE_MID = ('What ', 52, '48e8265099b50a6c4b5bfd7fdf8423351429b67349c4bb1be9e7f404cec1b520')
NOTE_END = ('strictly ', 47, 'a3a47fe4f8af309ab6c0b36099351008b395c81402e89a7fda2c990b2c394d34')
NOTE_REPL = ('[Removed for the publication: the text of prior/COORDINATOR_NOTE.md ({n:,} characters), a short note from us '
             'to the run that summarises an independent review of the earlier run\'s output; see "How this was produced" in '
             'the README of the materials.]')
src, dst, cnt_path = sys.argv[1:4]
cnt = Counter()
note_records = []


def find(s, p, start=0):
    """Position of the first occurrence of the phrase p = (first words, length, sha256) in s at or after start, or -1."""
    i = s.find(p[0], start)
    while i >= 0:
        if hashlib.sha256(s[i:i + p[1]].encode('utf-8')).hexdigest() == p[2]:
            return i
        i = s.find(p[0], i + 1)
    return -1


def text_of(d):
    c = (d.get('message') or {}).get('content') if isinstance(d.get('message'), dict) else None
    if isinstance(c, list) and len(c) == 1 and isinstance(c[0], dict) and c[0].get('type') == 'text':
        c = c[0].get('text')
    return c


def scrub_summary(x):
    if isinstance(x, str):
        if SEC6 in x and find(x, PROMPT) >= 0:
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


def scrub_note(x):
    if isinstance(x, str):   # each span from NOTE_START to the first NOTE_END after it, as the regex NOTE_START.*?NOTE_END
        parts, k = [], 0
        while (i := find(x, NOTE_START, k)) >= 0 and (j := find(x, NOTE_END, i + NOTE_START[1])) >= 0:
            n = j + NOTE_END[1] - i
            assert 1700 <= n <= 1840, n
            cnt['note_copies_removed'] += 1
            cnt['note_chars_removed'] += n
            parts += [x[k:i], NOTE_REPL.format(n=n)]
            k = i + n
        return ''.join(parts) + x[k:]
    if isinstance(x, list):
        return [scrub_note(v) for v in x]
    if isinstance(x, dict):
        return {k: scrub_note(v) for k, v in x.items()}
    return x


with gzip.open(src, 'rt', encoding='utf-8') as f, gzip.open(dst, 'wt', encoding='utf-8') as out:
    for line in f:
        d = json.loads(line)
        cnt['records'] += 1
        c = text_of(d)
        if d.get('type') == 'user' and isinstance(c, str) and find(c, PROMPT) == 0:
            cnt['runner_prompt_dropped'] += 1
            cnt['runner_prompt_chars'] += len(c)
            continue
        if d.get('type') == 'user' and d.get('isCompactSummary') and find(line, PROMPT) >= 0:
            before = cnt['summary_sections_removed']
            d = scrub_summary(d)
            assert cnt['summary_sections_removed'] == before + 1, d.get('timestamp')
            line = json.dumps(d, ensure_ascii=False)
            cnt['summaries'] += 1
        if d.get('type') in ('user', 'assistant', 'system') and find(line, NOTE_START) >= 0:
            before = cnt['note_copies_removed']
            d = scrub_note(d)
            assert cnt['note_copies_removed'] > before
            line = json.dumps(d, ensure_ascii=False)
            note_records.append({'type': d.get('type'), 'timestamp': d.get('timestamp'), 'copies': cnt['note_copies_removed'] - before})
        if d.get('type') in ('user', 'assistant', 'system'):
            for p in (PROMPT, NOTE_START, NOTE_MID):
                assert find(line, p) < 0, (p[0], d.get('type'), d.get('timestamp'))
        out.write(line.rstrip('\n') + '\n')
assert cnt['runner_prompt_dropped'] == 1, dict(cnt)
assert cnt['summaries'] == 3 and cnt['summary_sections_removed'] == 3, dict(cnt)
assert len(note_records) == 1 and note_records[0]['timestamp'].startswith('2026-12-31T20:20:43'), note_records
res = dict(cnt)
res['note_records'] = note_records
json.dump(res, open(cnt_path, 'w'), indent=1)
print(json.dumps(res))
