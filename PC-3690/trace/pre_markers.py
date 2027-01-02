#!/usr/bin/env python3
"""Remove the runner's command line from process listings in the redacted PC-3690 Codex stream, before codex_prep.py.

  python3 -I pre_markers.py <redacted.jsonl.gz> <out.jsonl.gz> <counts.json>

Some process listings (ps) made by the solver show the runner's own process (PID 1), whose command line is the Codex CLI
with the runner's options followed by the whole runner prompt. The prompt is not published. In every string value of
every line of the stream, each text line that contains the opening of the runner prompt or the runner's command
(CODEX followed by ' exec ') is cut from the start of the command (the Codex binary path, or the prompt opening if the
path is absent) to the end of the line, and the removed part is replaced by
  [runner command line removed: N characters; it holds the runner options and the runner prompt, prompt sha256 <16 hex>]
The ps columns in front of the command (PID, times, CPU, memory) are kept. The prompt opening is recognised by its
length OPEN_LEN and sha256 OPEN_SHA256 (the first OPEN_LEN characters of the prompt as sent), not by its words; the
prompt sha256 given in the marker is that of the runner's prompt file. Afterwards neither the opening nor the runner's
command occurs in any string (asserted).
Second, the due times of the two milestones of the runner prompt, where the run restated them (the "due" fields of the
milestone entries it wrote to status.json, key followed by ':' or '=', and one sentence of its plan.md), are replaced by
  [milestone due time removed]   and   [milestone due times removed]
(patterns DUE_KEY and DUE_SENT, which match any time, so that the times are not written here; afterwards no date and
time follows a "due" and no "due HH:MM UTC" remains, asserted).
Third, one sentence of the run's plan.md that gives the end time of the run is replaced by
  [time note withheld]
It is recognised by the generic pattern END_CAND and the sha256 END_SHA256 of the matched text, not by its words
(afterwards no match of END_CAND with that sha256 remains, asserted). Everything else is copied unchanged
(re-serialized as JSON, one object per line, gzip level 9).
"""
import gzip, hashlib, json, re, sys
from collections import Counter

OPEN_LEN = 60
# sha256 of the first OPEN_LEN characters of the prompt as sent, and the first 16 hex digits of the sha256 of the whole
# prompt file (computed once from the runner's prompt file, which is not published)
OPEN_SHA256 = 'f1b4632fd5932a0790038f9e6dca92e45a3248a95991034d599c1ed0166dd9af'
PROMPT_SHA16 = 'fad6c3c49de5913c'
START = 'You are '
CODEX = '/opt/codex/bin/codex'
# the due times of the two milestones of the runner prompt, as the run restated them in status.json and plan.md
DUE_KEY = re.compile(r"""(\bdue['"]?\s*[:=]\s*['"])\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ(?=['"])""")
DUE_SENT = re.compile(r'M1 due \d\d:\d\d UTC and M2 due \d\d:\d\d UTC on \d{4}-\d\d-\d\d\.')
DUE_LEFT = re.compile(r'\bdue\b[^,\n]{0,14}\d{4}-\d\d-\d\d[T ]\d\d:\d\d|\bdue \d\d:\d\d UTC')
DUE_MARK = '[milestone due time removed]'
DUE_SENT_MARK = '[milestone due times removed]'
# a sentence of plan.md giving the end time of the run (sha256 of the exact sentence; its words are not written here)
END_CAND = re.compile(r'\b[A-Z][a-z]* [a-z]+ is \d{4}-\d\d-\d\d \d\d:\d\d UTC\.')
END_SHA256 = 'b9836a19446ac431d3f3f632cfb1d6784e036262bd2f33a6100708b9c158bb22'
END_MARK = '[time note withheld]'


def is_open(s, i):
    return hashlib.sha256(s[i:i + OPEN_LEN].encode('utf-8')).hexdigest() == OPEN_SHA256


def find_open(s):
    i = s.find(START)
    while i >= 0:
        if is_open(s, i):
            return i
        i = s.find(START, i + 1)
    return -1


def runner_line(ln):
    """Start of the runner's command in a text line, or -1."""
    i = find_open(ln)
    c = ln.find(CODEX + ' exec ')
    if i >= 0:
        return c if 0 <= c < i else i
    return c


def fix(s, cnt):
    if find_open(s) < 0 and CODEX + ' exec ' not in s:
        return s
    out = []
    for ln in s.split('\n'):
        j = runner_line(ln)
        if j >= 0:
            cnt['lines_replaced'] += 1
            cnt['chars_removed'] += len(ln) - j
            ln = ln[:j] + (f'[runner command line removed: {len(ln) - j} characters; it holds the runner options and '
                           f'the runner prompt, prompt sha256 {PROMPT_SHA16}]')
        out.append(ln)
    cnt['strings_changed'] += 1
    return '\n'.join(out)


def due(s, cnt):
    s, k = DUE_KEY.subn(lambda m: m.group(1) + DUE_MARK, s)
    cnt['due_times_replaced'] += k
    s, k = DUE_SENT.subn(DUE_SENT_MARK, s)
    cnt['due_sentences_replaced'] += k
    def end(m):
        if not is_end(m.group(0)):
            return m.group(0)
        cnt['end_sentences_replaced'] += 1
        return END_MARK
    return END_CAND.sub(end, s)


def is_end(x):
    return hashlib.sha256(x.encode('utf-8')).hexdigest() == END_SHA256


def walk(x, cnt):
    if isinstance(x, str):
        return due(fix(x, cnt), cnt)
    if isinstance(x, list):
        return [walk(y, cnt) for y in x]
    if isinstance(x, dict):
        return {k: walk(v, cnt) for k, v in x.items()}
    return x


def has_open(x):
    if isinstance(x, str):
        return (find_open(x) >= 0 or CODEX + ' exec ' in x or DUE_LEFT.search(x) is not None
                or any(is_end(m.group(0)) for m in END_CAND.finditer(x)))
    if isinstance(x, list):
        return any(has_open(y) for y in x)
    if isinstance(x, dict):
        return any(has_open(v) for v in x.values())
    return False


def main():
    src, dst, counts = sys.argv[1:4]
    cnt = Counter()
    with gzip.open(src, 'rt', encoding='utf-8') as f, gzip.open(dst, 'wt', encoding='utf-8', compresslevel=9) as g:
        for line in f:
            d = json.loads(line)
            before = cnt['lines_replaced']
            d = walk(d, cnt)
            if cnt['lines_replaced'] > before:
                cnt['stream_lines_changed'] += 1
            assert not has_open(d)
            g.write(json.dumps(d, ensure_ascii=False) + '\n')
    json.dump(dict(cnt), open(counts, 'w'), indent=1, sort_keys=True)
    print(json.dumps(dict(cnt), sort_keys=True))


if __name__ == '__main__':
    main()
