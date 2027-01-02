#!/usr/bin/env python3
"""Remove the runner's command line from the process listings of the redacted Codex stream of the PC-6562 run.

  python3 -I codex_pre_prep.py <redacted.jsonl.gz> <out.jsonl.gz> <counts.json>

The runner started the solver as `codex exec <options> <runner prompt>`, so a process listing (ps) that shows the
solver's own process holds the runner prompt, which is not published. In every string value of every line of the
stream, each piece of text from CMD_MARK to the end of its line is replaced by REPL. A listing shows the command line
either in full (the options and the whole prompt, on one line) or cut at the listing's width; both are counted.
So that this file does not contain the text of the prompt, its opening sentence is recognised by its first words, its
length and the sha256 of its UTF-8 text (OPEN), not by the text itself. Asserted: every replaced piece that is longer
than the cut limit CUT contains the opening sentence right after the options, the numbers of full and cut pieces are
FULL and SHORT, and afterwards the opening sentence occurs in no string value of the output. Every other line is
copied unchanged (re-serialized as JSON). Then run codex_prep.py on the output.
In the PC-6562 record no process listing shows the solver's command line (FULL = SHORT = 0), so this pass changes
nothing; it is kept because its last assertion checks that the prompt's opening sentence occurs nowhere in the record.
(Same script as for PC-11581 with the constants OPEN, FULL and SHORT of this run.)
"""
import gzip, hashlib, json, sys
from collections import Counter

CMD_MARK = '/opt/codex/bin/codex exec'
OPEN = ('You are ', 218, '7959ad783cc2758422a45b9144e31a57868362ab2c63523a4d242bbe51a710b1')   # first words, length, sha256
REPL = '[command line of the runner process removed: it holds the runner prompt and the runner options ({n:,} characters)]'
CUT = 400
FULL, SHORT = 0, 0
src, dst, cnt_path = sys.argv[1:4]
cnt = Counter()


def find(s, p, start=0):
    """Position of the first occurrence of the phrase p = (first words, length, sha256) in s at or after start, or -1."""
    i = s.find(p[0], start)
    while i >= 0:
        if hashlib.sha256(s[i:i + p[1]].encode('utf-8')).hexdigest() == p[2]:
            return i
        i = s.find(p[0], i + 1)
    return -1


def scrub(s):
    parts, k = [], 0
    while (i := s.find(CMD_MARK, k)) >= 0:
        e = s.find('\n', i)
        e = len(s) if e < 0 else e
        piece = s[i:e]
        if len(piece) > CUT:
            assert find(piece, OPEN) >= 0, piece[:80]
            cnt['full_command_lines'] += 1
        else:
            cnt['cut_command_lines'] += 1
        cnt['command_line_chars_removed'] += len(piece)
        parts += [s[k:i], REPL.format(n=len(piece))]
        k = e
    return ''.join(parts) + s[k:]


def strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, list):
        for v in x:
            yield from strings(v)
    elif isinstance(x, dict):
        for v in x.values():
            yield from strings(v)


def walk(x):
    if isinstance(x, str):
        return scrub(x) if CMD_MARK in x else x
    if isinstance(x, list):
        return [walk(v) for v in x]
    if isinstance(x, dict):
        return {k: walk(v) for k, v in x.items()}
    return x


with gzip.open(src, 'rt', encoding='utf-8') as f, gzip.open(dst, 'wt', encoding='utf-8') as out:
    for line in f:
        cnt['lines'] += 1
        if CMD_MARK in line:
            d = walk(json.loads(line))
            line = json.dumps(d, ensure_ascii=False)
            cnt['lines_changed'] += 1
            it = d.get('item') or {}
            cnt[f"changed_{d.get('type')}_{it.get('type')}"] += 1
        assert all(find(v, OPEN) < 0 for v in strings(json.loads(line)))
        out.write(line.rstrip('\n') + '\n')
assert cnt['full_command_lines'] == FULL and cnt['cut_command_lines'] == SHORT, dict(cnt)
json.dump(dict(cnt), open(cnt_path, 'w'), indent=1)
print(json.dumps(dict(cnt), sort_keys=True))
