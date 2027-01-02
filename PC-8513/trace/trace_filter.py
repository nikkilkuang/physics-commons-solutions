#!/usr/bin/env python3
"""Pre-filter the redacted Codex `exec --json` stream of the PC-8513 run (2026-12-31 01:23 UTC to 2027-01-02 01:25 UTC)
before codex_prep.py.

  python3 -I trace_filter.py <redacted.jsonl.gz> <out.jsonl.gz> <counts.json> --w-src <file> [--w-src <file> ...]
      --w-focus <file> [--w-focus <file> ...] --task <task.md> --cmd-records N

This file holds no text of the runner prompt, of its template or of the runner's Stop hook: the prompt is recognised
by its length and SHA-256, read at run time from the first --w-src file, and the word windows of rules 3 and 4 are read
at run time from the instruction files given with --w-src / --w-focus (not published). Every string value of every line
of the stream is processed; nothing else is changed.

1. The runner's process command line. Some process listings show the harness process
   `/opt/codex/bin/codex exec <options> <runner prompt>`. In every string value, the part of each line from CMD_MARK to
   the end of the line is replaced by CMD_MARK + CMD_REPL (what is before CMD_MARK on that line, process-table
   columns, is kept; asserted: it holds no letters other than the process name and state). Asserted: --cmd-records
   lines change; the counts record how many of them held the whole prompt (with its newlines shown as spaces, length
   and SHA-256 checked) and how many were truncated by `ps` before it.
2. Afterwards the first 60 characters of the prompt (as sent, and with newlines shown as spaces) occur in no string
   value (asserted).
3. Milestone text. The runner prompt asked for milestones with due times; they are removed wherever they appear:
   (a) every JSON member `"milestones": [...]` (bracket-balanced, also with escaped quotes) has its value replaced by
   "[milestone text removed]" (the key is kept); (b) every remaining sentence (within a line, split after . ! ? followed by a space) that
   contains a word beginning with "milestone" (any case) or the word M1 or M2 is replaced by MS_REPL;
   (c) (added after the audit) in every string value that holds MS_REPL or a `"due": "<ISO time>"` line, every line
   that is a member "due", "done" or "evidence" of a milestone entry (six spaces of indentation, optionally after a
   line number `N:` or `N-` of `rg -n`), left over where a listing printed only part of status.json, is replaced by
   MS_REPL; (d) (added after the audit) every sentence that gives a deadline with a date and a clock time is
   replaced by TIME_REPL. Afterwards no `"due": "<ISO time>"` member and no such sentence is left (asserted).
4. Remaining words of the runner's instructions: every maximal run of words covered by 9-word windows of the --w-src
   files (the prompt as sent and its templates) or the --w-focus files (the Stop hook's focus notes and fixed sentences)
   that do not occur in the run's task.md (--task, the public problem statement) is replaced by W_REPL. Words are
   letters and digits (Unicode), compared in lower case. Any 20-word window is also covered by 9-word windows. Afterwards
   no such window is left (asserted).
5. Target wording: the same with 6-word windows of the target section of the first --w-src file (from its heading
   "## Target" to the next heading) that do not occur in task.md. Afterwards no such window is left (asserted).
The counts of every rule are written to <counts.json>.
"""
import argparse, gzip, hashlib, json, re
from collections import Counter

CMD_MARK = '/opt/codex/bin/codex exec '
CMD_REPL = '[rest of the command line removed: the harness options and the runner prompt ({n:,} characters)]'
MS_JSON_REPL = '"[milestone text removed]"'
MS_REPL = '[milestone text removed]'
W_REPL = '[words of the runner instructions removed]'
TOK = re.compile(r'[^\W_]+', re.U)
MS = re.compile(r'(?i:\bmilestone)|\bM[12]\b')
MS_KEY = re.compile(r'\\*"milestones\\*"\s*:\s*\[')
SENT = re.compile(r'(?<=[.!?])\s+')
DONE = re.compile(r'\\*"milestones\\*"\s*:\s*\\*"\[milestone text removed\]\\*"')   # a member already done by 3(a)
MS_MEMBER = re.compile(r'^((?:\d+[:-])? {6})\\*"(?:due|done|evidence)\\*"\s*:.*$', re.M)   # rule 3(c)
DUE_LINE = re.compile(r'\\*"due\\*"\s*:\s*\\*"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}')
DEADLINE = re.compile(r'(?i)\bdeadline\b\W{0,3}(?:\w+\s+){0,2}\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}')   # rule 3(d)
TIME_REPL = '[time note withheld]'


def sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def toks(s):
    return [m.group(0).lower() for m in TOK.finditer(s)]


def wins(t, n):
    return {' '.join(t[i:i + n]) for i in range(len(t) - n + 1)}


def walk(o, f):
    if isinstance(o, str):
        return f(o)
    if isinstance(o, list):
        return [walk(v, f) for v in o]
    if isinstance(o, dict):
        return {k: walk(v, f) for k, v in o.items()}
    return o


def strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from strings(v)


def cmd_sub(s, cnt, prompt_flat, heads):
    if CMD_MARK not in s:
        return s
    out = []
    for line in s.split('\n'):
        if CMD_MARK in line:
            k = line.index(CMD_MARK)
            head, tail = line[:k], line[k + len(CMD_MARK):]
            assert re.fullmatch(r'[\s\d.:,%+<>/-]*(?:codex\s+|S\w*\s+)*[\s\d.:,%+<>/-]*(?:codex\s+)?', head) or \
                head.endswith('\\n') or not re.search(r'[A-Za-z]', head.replace('codex', '').replace('Ssl', '')), head
            heads[head.strip()] += 1
            if prompt_flat in tail:
                cnt['cmd_lines_with_whole_prompt'] += 1
                j = tail.index(prompt_flat)
                assert sha(tail[j:j + len(prompt_flat)]) == sha(prompt_flat)
            else:
                cnt['cmd_lines_truncated_before_prompt'] += 1
            out.append(head + CMD_MARK + CMD_REPL.format(n=len(tail)))
            cnt['cmd_lines'] += 1
            cnt['cmd_chars'] += len(tail)
        else:
            out.append(line)
    return '\n'.join(out)


def ms_json(s, cnt):
    pos = 0
    while True:
        m = MS_KEY.search(s, pos)
        if not m:
            return s
        i = m.end() - 1          # the opening bracket
        depth, j = 0, i
        while j < len(s):
            if s[j] == '[':
                depth += 1
            elif s[j] == ']':
                depth -= 1
                if depth == 0:
                    break
            j += 1
        if j >= len(s):          # unbalanced (a cut or a partial listing): remove to the end of the line
            e = s.find('\n', i)
            j = (len(s) if e < 0 else e) - 1
            cnt['ms_json_unbalanced'] += 1
        cnt['ms_json'] += 1
        cnt['ms_json_chars'] += j + 1 - i
        s = s[:i] + MS_JSON_REPL + s[j + 1:]
        pos = i + len(MS_JSON_REPL)


def ms_left(s):
    return MS.search(DONE.sub('', s))


def ms_sent(s, cnt):
    if not ms_left(s):
        return s
    lines = s.split('\n')
    for a, line in enumerate(lines):
        if not ms_left(line):
            continue
        parts = SENT.split(line)
        seps = SENT.findall(line)
        new = []
        for p in parts:
            if ms_left(p):
                cnt['ms_sentences'] += 1
                cnt['ms_sentence_chars'] += len(p)
                lead = len(p) - len(p.lstrip())
                new.append(p[:lead] + MS_REPL)
            else:
                new.append(p)
        line2 = new[0]
        for sep, p in zip(seps, new[1:]):
            line2 += sep + p
        lines[a] = line2
    return '\n'.join(lines)


def ms_members(s, cnt):
    if MS_REPL not in s and not DUE_LINE.search(s):
        return s

    def rep(m):
        cnt['ms_member_lines'] += 1
        cnt['ms_member_chars'] += len(m.group(0)) - len(m.group(1))
        return m.group(1) + MS_REPL
    return MS_MEMBER.sub(rep, s)


def deadline_sent(s, cnt):
    if not DEADLINE.search(s):
        return s
    lines = s.split('\n')
    for a, line in enumerate(lines):
        if not DEADLINE.search(line):
            continue
        parts, seps = SENT.split(line), SENT.findall(line)
        new = []
        for p in parts:
            if DEADLINE.search(p):
                cnt['deadline_sentences'] += 1
                cnt['deadline_sentence_chars'] += len(p)
                lead = len(p) - len(p.lstrip())
                new.append(p[:lead] + TIME_REPL)
            else:
                new.append(p)
        line2 = new[0]
        for sep, p in zip(seps, new[1:]):
            line2 += sep + p
        lines[a] = line2
    return '\n'.join(lines)


def w_sub(s, W, cnt, n, key):
    ms = list(TOK.finditer(s))
    if len(ms) < n:
        return s
    t = [m.group(0).lower() for m in ms]
    cov = [False] * len(t)
    hit = False
    for k in range(len(t) - n + 1):
        if ' '.join(t[k:k + n]) in W:
            hit = True
            for q in range(k, k + n):
                cov[q] = True
    if not hit:
        return s
    spans, k = [], 0
    while k < len(t):
        if cov[k]:
            q = k
            while q + 1 < len(t) and cov[q + 1]:
                q += 1
            spans.append((ms[k].start(), ms[q].end()))
            k = q + 1
        else:
            k += 1
    for a, b in reversed(spans):
        cnt[key + '_runs'] += 1
        cnt[key + '_chars'] += b - a
        s = s[:a] + W_REPL + s[b:]
    return s


def any_window(s, W, n):
    t = toks(s)
    return any(' '.join(t[k:k + n]) in W for k in range(len(t) - n + 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src'); ap.add_argument('out'); ap.add_argument('counts')
    ap.add_argument('--w-src', action='append', required=True)
    ap.add_argument('--w-focus', action='append', required=True)
    ap.add_argument('--task', required=True)
    ap.add_argument('--cmd-records', type=int, required=True)
    a = ap.parse_args()
    prompt = open(a.w_src[0], encoding='utf-8').read()
    prompt_s = prompt.strip()
    prompt_flat = prompt_s.replace('\n', ' ')
    openings = {prompt_s[:60], prompt_flat[:60]}
    task = open(a.task, encoding='utf-8').read()
    tt = toks(task)
    W = set()
    for p in a.w_src + a.w_focus:
        W |= wins(toks(open(p, encoding='utf-8').read()), 9)
    W -= wins(tt, 9)
    W20 = set()
    for p in a.w_src + a.w_focus:
        W20 |= wins(toks(open(p, encoding='utf-8').read()), 20)
    W20 -= wins(tt, 20)
    i0 = prompt.index('## Target')
    i1 = prompt.index('\n## ', i0 + 1)
    W6 = wins(toks(prompt[i0:i1]), 6) - wins(tt, 6)
    cnt = Counter(prompt_chars=len(prompt_s), prompt_sha256_prefix=int(sha(prompt_s)[:8], 16), w9=len(W), w20=len(W20),
                  w6=len(W6))
    heads = Counter()
    lines = gzip.open(a.src, 'rt', encoding='utf-8').read().splitlines()
    recs = [json.loads(l) for l in lines]
    cnt['lines'] = len(recs)
    # windows present before (for the report)
    for r in recs:
        for s in strings(r):
            if any_window(s, W20, 20):
                cnt['strings_with_w20_before'] += 1
            if any_window(s, W, 9):
                cnt['strings_with_w9_before'] += 1
            if any_window(s, W6, 6):
                cnt['strings_with_w6_before'] += 1
    out = []
    for r in recs:
        before = json.dumps(r, ensure_ascii=False, sort_keys=True)
        r = walk(r, lambda s: cmd_sub(s, cnt, prompt_flat, heads))
        r = walk(r, lambda s: ms_sent(ms_json(s, cnt), cnt))
        r = walk(r, lambda s: deadline_sent(ms_members(s, cnt), cnt))
        r = walk(r, lambda s: w_sub(s, W, cnt, 9, 'w9'))
        r = walk(r, lambda s: w_sub(s, W6, cnt, 6, 'w6'))
        if json.dumps(r, ensure_ascii=False, sort_keys=True) != before:
            cnt['lines_changed'] += 1
            if r.get('type') == 'item.completed':
                cnt['completed_items_changed'] += 1
        out.append(r)
    cmd_records = 0
    for r in out:
        ss = list(strings(r))
        if r.get('type') == 'item.completed' and any(CMD_MARK + '[rest of the command line removed' in s for s in ss):
            cmd_records += 1
        for s in ss:
            assert not any(o in s for o in openings), 'prompt opening left'
            assert not any_window(s, W, 9), 'window left'
            assert not any_window(s, W6, 6), 'target window left'
            assert not MS.search(DONE.sub('', s).replace(MS_REPL, '')), 'milestone text left'
            assert not DUE_LINE.search(s), 'milestone due time left'
            assert not DEADLINE.search(s), 'deadline time left'
    cnt['cmd_records'] = cmd_records
    assert cmd_records == a.cmd_records, (cmd_records, dict(cnt))
    with gzip.open(a.out, 'wt', encoding='utf-8') as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    res = dict(cnt)
    res['cmd_line_heads'] = dict(heads)
    json.dump(res, open(a.counts, 'w'), indent=1, sort_keys=True)
    print(json.dumps(res, sort_keys=True))


if __name__ == '__main__':
    main()
