#!/usr/bin/env python3
"""Prepare one redacted Claude Code session file of the stellarator-coil-reconstruction run (Problem 36; 2026-12-31 02:20 UTC
to 2027-01-02 02:17 UTC) before runner/pctrace_prep.py.

  python3 -I pre_prep.py <redacted.jsonl.gz> <out.jsonl.gz> <counts.json> --w-src <file> [--w-src <file>] \
      --w-focus <file> [--w-focus <file>] --task <task.md> [--main]

Rules of publish/PC-013158 and publish/PC-002878 (_internal/tools/pre_prep.py), adapted to this run. This file holds no text
of the runner prompt or of the runner's Stop hook: the prompt and the hook's focus note are recognised by their length and
sha256, the sections of the compaction summaries by their place, and the word windows of rule 6 are read at run time from the
instruction files given with --w-src / --w-focus (not published).

1. (--main) The runner prompt: the first user message of the main session is the task prompt of the runner, which is not
   published. The user record whose content is the string of length PROMPT_LEN with sha256 PROMPT_SHA256 keeps its place and
   time, and its content is replaced by PROMPT_REPL (asserted: exactly one).
2. Compaction summaries (user records with isCompactSummary; asserted: 20 in the main session, as counted with --summaries).
   (a) the body of "## 6. All user messages" up to the heading "## 7." copies the user messages of the session (the runner
   prompt, the Stop-hook messages; in a subagent: the brief of the main agent): replaced by SEC6_REPL;
   (b) the body of "## 1. Primary Request and Intent" up to "## 2." restates the runner prompt (the task as given, the
   deadline, the bar and the target, the rules of the hook) before the state of the work: replaced by SEC1_REPL; the state
   of the work is also in sections 3 to 8, which are kept;
   (c) the body of "## 9. Optional Next Step" up to Claude Code's fixed closing text quotes the latest user messages (the
   prompt or the hook): replaced by SEC9_REPL.
3. (--main) The Stop hook: each user message that begins with HOOK_HEAD has its text after HOOK_HEAD replaced by HOOK_REPL,
   which names the time remaining without its value (asserted: --hooks messages). In every other string value, each copy of the focus note
   (length and sha256 FOCUS) is replaced by FOCUS_REPL.
4. The runner's process command line: some process listings show the runner's own process `claude -p <prompt> <options>`.
   In every string value, each line that contains CMD_MARK is replaced by CMD_REPL, keeping the numeric columns before it
   (asserted: --cmd-records records change).
5. Afterwards the first 60 characters of the prompt (length 60, sha256 OPEN60) occur in no string value of any record of
   type user, assistant, system or attachment (asserted).
6. Remaining words of the runner's instructions: in every string value of the records of type user, assistant, system and
   attachment, every maximal run of words covered by 9-word windows of the --w-src files (the runner prompt as sent and its
   template) or of the --w-focus files (the hook's focus note and the fixed sentences of the hook), which do not occur in the
   public task.md (--task), is replaced by W9_REPL. Words are letters and digits (Unicode), compared in lower case; the span
   replaced runs from the first to the last character of the covered words. Afterwards no such window is left (asserted).
7. Target and milestone wording: the same with 6-word windows of the target and milestone parts of the first --w-src file
   (from its heading "## Goal" to "## Read first" and from "## Milestones" to "## Deliverables") that do not occur in the
   public task.md. Afterwards no such window is left (asserted).
8. Time-left notes: in the same string values, first every mention of the Stop hook followed within the sentence by "until
   the deadline" (the agent's paraphrase of the hook's request; pattern HOOK_PARA) is replaced by W9_REPL; then every amount
   of time (in digits, or a number word, "many", "several", "a few") followed by "left", "remaining", "to go" or "before /
   until / to the deadline" (with an optional "~", "about" and the like before it), every "the remaining" followed by
   hours or minutes, every "time left" or "time remaining" followed by an amount, every "deadline (is) at" followed by a
   clock time, and every environment value DEADLINE=<number> is replaced by TIME_REPL (patterns TIME_LEFT). Afterwards
   none of either is left (asserted).
9. Cadence and remaining time: in the same string values, every "at least hourly" and "keep it current hourly" (the agent's
   restatement of the runner's rule on the status file; pattern CAD_RULE) is replaced by W9_REPL; then every "next" (due,
   update, before) followed by a clock time, every hourly update that is (over)due, every remaining "hourly", "due" (not
   "due to") and "overdue", and every "the remaining time" (with a clock time in brackets after it) is replaced by
   TIME_REPL (pattern CAD_TIME). Afterwards none of either is left (asserted).
Every other record is copied unchanged (re-serialized as JSON). The counts of every rule are written to <counts.json>.
"""
import argparse, gzip, hashlib, json, re
from collections import Counter

PROMPT_LEN = 11374
PROMPT_SHA256 = 'e675b26a621c166dd003bb6f5ed8b2b5588d37a23ca048f11176391c4f1c5bd9'
OPEN60 = '0e13c68d3c18ce17ee625cc5090c7d98e15fd7f3953e41799bd8af75b7279478'
OPEN_WORDS = 'You are '
FOCUS = ('Work on ', 633, '8cd05a2235cb88828e0d56f0947db24f568cb5edbeb09358c884d96086ed46ce')
HOOK_HEAD = 'Stop hook feedback:\n'
HOOK_TIME = re.compile(r'Time remaining: (\d+) h (\d+) min\.')
CMD_MARK = 'claude -p '
PROMPT_REPL = ('[Removed for the publication: the first message of the session, the task prompt of our runner '
               '({n:,} characters). It is not published; what it gave the agent is summarised in trace/README.md.]')
SEC6_REPL = ('\n\n[Removed for the publication: the body of this section of the compaction summary copies the user messages of '
             'the session (the runner prompt and the Stop-hook messages, or the brief of a subagent) ({n:,} characters).]\n\n')
SEC1_REPL = ('\n\n[Removed for the publication: the body of this section of the compaction summary restates the runner prompt '
             'and gives the state of the work; the state is also in sections 3 to 8 ({n:,} characters).]\n\n')
SEC9_REPL = ('\n\n[Removed for the publication: the body of this section of the compaction summary (the next step) quotes the '
             'user messages ({n:,} characters).]\n\n')
HOOK_REPL = ('[Removed for the publication: the rest of the message of the runner\'s Stop hook ({n:,} characters): the time '
             'remaining and a standing reminder of the runner.]')
FOCUS_REPL = '[standing reminder of the runner\'s Stop hook removed]'
CMD_REPL = '[command line of the runner process removed: it holds the runner prompt and the runner options]'
W9_REPL = '[words of the runner instructions removed]'
TIME_REPL = '[time note withheld]'
_DUR = r'\d+(?:\.\d+)?\s*(?:(?:h|hrs?|hours?)(?:\s*\d+\s*(?:min|mins|minutes?))?|min|mins|minutes?)\b'
_NUMW = r'(?:many|several|a few|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|\d+(?:\.\d+)?)'
TIME_LEFT = re.compile(r'(?i)(?:(?:~|≈|about|roughly|approximately|around)\s*)?(?<![\w.])(?:' + _DUR + r'|\b' + _NUMW
                       + r'\s+(?:more\s+)?(?:hours?|minutes?))\s+(?:(?:are|is)\s+)?(?:left|remaining|to go|(?:before|until|to) the deadline)\b'
                       + r'|\bthe remaining (?:\d+(?:\.\d+)?\s*)?(?:hours?|minutes?)\b'
                       + r'|\btime (?:left|remaining)\s*[:=]?\s*~?' + _DUR
                       + r'|(?:\bthe )?\bdeadline (?:is )?at \d{1,2}:\d{2}(?::\d{2})?(?: UTC)?|\bDEADLINE=\d+')
CAD_RULE = re.compile(r'(?i)\b(?:must be (?:refreshed )?)?at least hourly\b|\bkeep it current hourly\b')
CAD_TIME = re.compile(r'(?i)\bnext(?: hourly)?(?: update)?(?: due)?(?: before)?\s*(?:~|≈)?\s*\d{1,2}:\d{2}(?: UTC)?'
                      r'|\b(?:the )?hourly (?:status )?update (?:is )?(?:over)?due\b'
                      r'|\bthe remaining time(?:\s*\((?:until )?(?:about |~|≈\s*)?\d{1,2}:\d{2}(?::\d{2})?(?: UTC)?\))?'
                      r'|\b(?:now )?(?:over)?due(?: now)?\b(?!\s+to\b)|\bhourly\b')
HOOK_PARA = re.compile(r'(?i)(?:\bthe )?\bstop hook(?: asked for|:)[^.;()\n]{0,60}?until the deadline')
SEC9_END = ('\nIf specific details from before compaction', '\nIf you need specific details from before compaction')
TOK = re.compile(r'[^\W_]+', re.U)
CONVERTED = ('user', 'assistant', 'system', 'attachment')


def sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def toks(s):
    return [m.group(0).lower() for m in TOK.finditer(s)]


def wins(t, n):
    return {' '.join(t[i:i + n]) for i in range(len(t) - n + 1)}


def has_open(s):
    i = s.find(OPEN_WORDS)
    while i >= 0:
        if sha(s[i:i + 60]) == OPEN60:
            return True
        i = s.find(OPEN_WORDS, i + 1)
    return False


def section(s, head, nxt_pat, repl, cnt, key):
    i = s.find(head)
    if i < 0:
        return s
    a = i + len(head)
    if isinstance(nxt_pat, tuple):
        js = [s.rfind(e) for e in nxt_pat]
        js = [j for j in js if j > a]
        j = min(js) if js else -1
    else:
        m = re.compile(nxt_pat, re.M).search(s, a)
        j = m.start() if m else -1
    assert j > a, (key, head)
    cnt[key] += 1
    cnt[key + '_chars'] += j - a
    return s[:a] + repl.format(n=j - a) + s[j:]


def focus_sub(s, cnt):
    w, n, h = FOCUS
    i = s.find(w)
    while i >= 0:
        if sha(s[i:i + n]) == h:
            s = s[:i] + FOCUS_REPL + s[i + n:]
            cnt['focus_copies'] += 1
            i = s.find(w, i + len(FOCUS_REPL))
        else:
            i = s.find(w, i + 1)
    return s


def cmd_sub(s, cnt):
    if CMD_MARK not in s:
        return s
    out = []
    for line in s.split('\n'):
        if CMD_MARK in line:
            k = line.index(CMD_MARK)
            head = line[:k]
            keep = head if re.fullmatch(r'[\s\d.:,%-]*', head) else ''
            out.append(keep + CMD_REPL)
            cnt['cmd_lines'] += 1
            cnt['cmd_chars'] += len(line) - len(keep)
        else:
            out.append(line)
    return '\n'.join(out)


def w9_sub(s, W, cnt, n=9, key='w9'):
    ms = list(TOK.finditer(s))
    if len(ms) < n:
        return s
    t = [m.group(0).lower() for m in ms]
    cov = [False] * len(t)
    for k in range(len(t) - n + 1):
        if ' '.join(t[k:k + n]) in W:
            for q in range(k, k + n):
                cov[q] = True
    if not any(cov):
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
        s = s[:a] + W9_REPL + s[b:]
    return s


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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src'); ap.add_argument('out'); ap.add_argument('counts')
    ap.add_argument('--w-src', action='append', required=True)
    ap.add_argument('--w-focus', action='append', required=True)
    ap.add_argument('--task', required=True)
    ap.add_argument('--main', action='store_true')
    ap.add_argument('--summaries', type=int, required=True)
    ap.add_argument('--hooks', type=int, default=0)
    ap.add_argument('--cmd-records', type=int, default=0)
    a = ap.parse_args()
    pub = wins(toks(open(a.task, encoding='utf-8').read()), 9)
    W = set()
    for p in a.w_src + a.w_focus:
        W |= wins(toks(open(p, encoding='utf-8').read()), 9)
    W -= pub
    tp = open(a.w_src[0], encoding='utf-8').read()
    W6 = set()
    for part in (tp[tp.index('## Goal'):tp.index('## Read first')], tp[tp.index('## Milestones'):tp.index('## Deliverables')]):
        W6 |= wins(toks(part), 6)
    W6 -= wins(toks(open(a.task, encoding='utf-8').read()), 6)
    cnt = Counter()
    recs = [json.loads(l) for l in gzip.open(a.src, 'rt', encoding='utf-8')]
    out = []
    for r in recs:
        t = r.get('type')
        before = json.dumps(r, ensure_ascii=False, sort_keys=True)
        m = r.get('message') if isinstance(r.get('message'), dict) else None
        ct = m.get('content') if m else None
        if t == 'user' and isinstance(ct, str):
            if a.main and len(ct) == PROMPT_LEN and sha(ct) == PROMPT_SHA256:
                m['content'] = PROMPT_REPL.format(n=len(ct))
                cnt['prompt'] += 1
            elif r.get('isCompactSummary'):
                s = ct
                s = section(s, '## 6. All user messages', r'^## 7\.', SEC6_REPL, cnt, 'sec6')
                s = section(s, '## 1. Primary Request and Intent', r'^## 2\.', SEC1_REPL, cnt, 'sec1')
                s = section(s, '## 9. Optional Next Step', SEC9_END, SEC9_REPL, cnt, 'sec9')
                m['content'] = s
                cnt['summaries'] += 1
            elif a.main and ct.startswith(HOOK_HEAD):
                body = ct[len(HOOK_HEAD):]
                mt = HOOK_TIME.match(body)
                assert mt, body[:40]
                m['content'] = HOOK_HEAD + HOOK_REPL.format(n=len(body))
                cnt['hooks'] += 1
        if t in CONVERTED:
            r = walk(r, lambda s: cmd_sub(focus_sub(s, cnt), cnt))
        after = json.dumps(r, ensure_ascii=False, sort_keys=True)
        if CMD_REPL in after and CMD_REPL not in before:
            cnt['cmd_records'] += 1
        out.append(r)
    # rule 5
    for r in out:
        if r.get('type') in CONVERTED:
            for s in strings(r):
                assert not has_open(s), 'prompt opening left'
    # rule 6
    for i, r in enumerate(out):
        if r.get('type') in CONVERTED:
            out[i] = walk(r, lambda s: w9_sub(s, W, cnt))
    for r in out:
        if r.get('type') in CONVERTED:
            for s in strings(r):
                t = toks(s)
                assert not any(' '.join(t[k:k + 9]) in W for k in range(len(t) - 8)), 'window left'
    # rule 7
    for i, r in enumerate(out):
        if r.get('type') in CONVERTED:
            out[i] = walk(r, lambda s: w9_sub(s, W6, cnt, 6, 'w6'))
    for r in out:
        if r.get('type') in CONVERTED:
            for s in strings(r):
                t = toks(s)
                assert not any(' '.join(t[k:k + 6]) in W6 for k in range(len(t) - 5)), 'target window left'
    # rule 8
    def time_sub(s):
        k = len(HOOK_PARA.findall(s))
        cnt['hook_para'] += k
        if k:
            s = HOOK_PARA.sub(W9_REPL, s)
        n = len(TIME_LEFT.findall(s))
        cnt['time_notes'] += n
        if n:
            s = TIME_LEFT.sub(TIME_REPL, s)
        k = len(CAD_RULE.findall(s))
        cnt['cadence_rule'] += k
        if k:
            s = CAD_RULE.sub(W9_REPL, s)
        n = len(CAD_TIME.findall(s))
        cnt['cadence_time'] += n
        return CAD_TIME.sub(TIME_REPL, s) if n else s
    for i, r in enumerate(out):
        if r.get('type') in CONVERTED:
            out[i] = walk(r, time_sub)
    for r in out:
        if r.get('type') in CONVERTED:
            for s in strings(r):
                assert not (TIME_LEFT.search(s) or HOOK_PARA.search(s) or CAD_RULE.search(s) or CAD_TIME.search(s)), 'time note left'
    assert cnt['summaries'] == a.summaries == cnt['sec6'] == cnt['sec1'] == cnt['sec9'], dict(cnt)
    assert cnt['hooks'] == a.hooks, dict(cnt)
    assert cnt['cmd_records'] == a.cmd_records, dict(cnt)
    assert cnt['prompt'] == (1 if a.main else 0), dict(cnt)
    with gzip.open(a.out, 'wt', encoding='utf-8') as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    json.dump(dict(cnt), open(a.counts, 'w'), indent=1, sort_keys=True)
    print(json.dumps(dict(cnt), sort_keys=True))


if __name__ == '__main__':
    main()
