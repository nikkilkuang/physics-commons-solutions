#!/usr/bin/env python3
"""Prepare one redacted Claude Code session file of the PC-2878 v2 run (the whole run, 2026-12-31 01:51 UTC to
2027-01-02 01:44 UTC) before runner/pctrace_prep.py.

  python3 -I pre_prep.py <redacted.jsonl.gz> <out.jsonl.gz> <counts.json> --cmd-records N [--main --hook-records H]

No text of the runner prompt or of the runner's Stop hook is written in this file: passages are recognised by their
length and sha256, or by their place in a compaction summary, not by their words.

1. (--main only) Drop the runner prompt: the first user message of the main session file is the task prompt of the runner,
   which is not published. Every user record whose content is a string beginning with the runner prompt is dropped
   (asserted: exactly one). Its opening sentence is recognised by the length PROMPT_LEN and the sha256 PROMPT_SHA256 of
   that sentence (functions is_start, has_prompt). Same rule as in the PC-7995 and PC-4690 packages.
2. (--main only) The compaction summaries. Each of the 23 compaction summaries of the main session has a section
   "## 6. All user messages" that copies the opening message (the runner prompt) and the Stop-hook messages received until
   then: the body of that section, up to the next heading "## 7", is replaced by SEC6_REPL. The last section, "## 9.
   Optional Next Step", quotes the latest user messages (the runner prompt or a Stop-hook message): its body, up to the
   fixed closing text of Claude Code's summaries (SEC9_END, its last occurrence), is replaced by SEC9_REPL (asserted: 23).
   The compaction summaries of the subagents copy the subagent's brief (written by the main agent, already the first
   message of the subagent's record) and are kept.
2b. (--main only) In the compaction summaries, the passages that restate the runner prompt beyond the public task, found by
   their place: in section 1 the paragraph that begins "**Target:**", up to the list that begins "- Start" (the target as
   given, what to cite, the fallback, how the run is judged), in all 23 summaries (TARGET_REPL); in section 7 of the first
   summary the block of the milestones M1 and M2, up to the block "**Full solution**" (MILESTONE_REPL); a sentence that
   begins "Keep log.md" and ends with a rule on the claim (first and second summary; CLAIM_REPL); the due times of the
   milestones (DUE_REPL). Counts are asserted (PARA_EXPECTED).
2c. The run's memory note `pc2878-run.md` has a "Why" and a "How to apply" line that restate rules of the runner prompt
   (how the run is judged, publishing, claims, time stamps, status cadence, request rates). In every string value of
   every record these two lines, wherever the note is written or printed, are replaced by MEMO_REPL (the links after them
   are kept). The "Why" line is recognised by its length and sha256 (WHY). Counts per file are reported; afterwards the
   line occurs in no record (asserted).
3. The runner's process command line in tool outputs. Some process listings (ps, pgrep) made by the main agent and by
   referee subagents show the runner's own process, whose command line is `claude -p <the runner prompt> <options>`. In
   every string value of every record, each line that contains CMD_MARK is replaced by REPL, keeping a leading process id
   (asserted: exactly N records of type user, assistant or system change, N from --cmd-records).
4. The runner's Stop hook. When the agent ended its turn, the hook (runner/stop_hook_v2.py) answered "Stop hook feedback:"
   with the time remaining and one of two fixed texts: a reminder of the task (HOOK_BODIES 'focus', 491 characters) or, if
   no file had changed, a request to finish (HOOK_BODIES 'idle', 250 characters), both recognised by length and sha256.
   (--main only) In each such user message everything after "Stop hook feedback:" is replaced by HOOK_REPL (asserted: H
   messages, H from --hook-records). In every other string value of every record each copy of either text, with the time
   remaining before it, is replaced by HOOK_COPY_REPL.
4b. (--main only) Quotations of the Stop-hook reminder in the agent's own words. The main agent quotes parts of the
   reminder in its compaction summaries: every occurrence (either case of the first letter) of its first nine words or of
   its two closing sentences, recognised by length and sha256 (HOOK_QUOTES), is replaced by HOOK_QUOTE_REPL. Count
   reported and asserted (QUOTES_EXPECTED).
5. (--main only) Tool outputs that print the run's own session file. Every string value of a user record (tool result)
   that still contains the opening sentence of the runner prompt after steps 1-4 is replaced by SELF_REPL (asserted:
   SELF_EXPECTED records).
Afterwards the opening sentence of the runner prompt, the Stop-hook texts and the memory-note line occur in no user,
assistant or system record and in no queued_command attachment (asserted). Every other record is copied unchanged
(re-serialized as JSON).
"""
import gzip, hashlib, json, re, sys
from collections import Counter

PROMPT_LEN = 73   # the opening sentence of the runner prompt: its length and sha256 (UTF-8)
PROMPT_SHA256 = 'e208916b5324dae28a066c0ec45dee5379f1fe9aa46e273fc40ca67d34ab8b48'
PROMPT_WORDS = 'You are '   # its first two words, where the search for it starts
CMD_MARK = 'claude -p ' + PROMPT_WORDS.strip()   # some listings cut the command line right after these words
HOOK_HEAD = 'Stop hook feedback:\n'
# the two fixed texts of the Stop hook: (first words, length, sha256)
HOOK_BODIES = {'focus': ('Work on ', 491, '945e1b085d73c2a6a28008ac2bd7b7bb6593daec960135529c72e349cfc0158f'),
               'idle': ('No files ', 250, '96dd75b3b0dd610e6fe44fed8269a5783f18e869057e5106544f59a776a97597')}
HOOK_TIME = re.compile(r'Time remaining: \d+ h \d+ min\. ')
# quotations of parts of the focus text in the agent's own words: (first word, length, sha256 of the passage with its
# first letter in lower case); its first nine words (53 characters) and its two closing sentences (90 characters)
HOOK_QUOTES = [('work on ', 53, '9dd85300d134cc9ae3c253d74d94c5e84d33d228b88c107f1c49e2a69762c3eb'),
               ('do not ', 90, '81dc6ac1183d1012e35bbb0122761e76e9be8c9944533e9289a3caaf6f8be74a')]


def is_start(s):
    return hashlib.sha256(s[:PROMPT_LEN].encode('utf-8')).hexdigest() == PROMPT_SHA256


def has_prompt(s):
    i = s.find(PROMPT_WORDS)
    while i >= 0:
        if is_start(s[i:]):
            return True
        i = s.find(PROMPT_WORDS, i + 1)
    return False


def hook_spans(s):
    """(start, end, kind) of each copy of a Stop-hook text in s, start extended over a 'Time remaining: ...' before it."""
    out = []
    for kind, (w, n, h) in HOOK_BODIES.items():
        i = s.find(w)
        while i >= 0:
            if hashlib.sha256(s[i:i + n].encode('utf-8')).hexdigest() == h:
                a = i
                for m in HOOK_TIME.finditer(s, max(0, i - 40), i):
                    if m.end() == i:
                        a = m.start()
                out.append((a, i + n, kind))
                i = s.find(w, i + n)
            else:
                i = s.find(w, i + 1)
    return sorted(out)


def quote_spans(s):
    out = []
    for w0, n, h in HOOK_QUOTES:
        for w in (w0, w0[0].upper() + w0[1:]):
            i = s.find(w)
            while i >= 0:
                q = w0[0] + s[i + 1:i + n]
                if hashlib.sha256(q.encode('utf-8')).hexdigest() == h:
                    out.append((i, i + n))
                i = s.find(w, i + 1)
    return sorted(out)


REPL = '[command line of the runner process removed: it holds the runner prompt and the runner options]'
SEC6 = '## 6. All user messages'
SEC6_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: it copies the user '
             'messages of the session, that is, the runner prompt, which is not published, and the Stop-hook messages received '
             'until then, if any ({n:,} characters removed).]\n\n')
SEC9 = '## 9. Optional Next Step'
SEC9_END = '\nIf you need specific details from before compaction'   # the fixed closing text of Claude Code's summaries
SEC9_REPL = ('\n\n[The body of this section of the compaction summary (the next step) is removed for the publication: it '
             'quotes the runner prompt or the Stop-hook messages ({n:,} characters removed).]\n')
TARGET_REPL = ('[Removed for the publication: this part of the compaction summary restates parts of the runner prompt (the '
               'target as given, what to cite, what to do if the target is not reached, and how the run is judged) ({n:,} '
               'characters).]')
MILESTONE_REPL = ('[Removed for the publication: the definitions of the milestones M1 and M2 as given in the runner prompt '
                  '({n:,} characters).]')
CLAIM_REPL = '[Removed for the publication: a rule of the runner prompt on the records and the claim ({n:,} characters).]'
DUE_REPL = '[due time removed]'
PARA = [('target', re.compile(r'\*\*Target:\*\*.*?(?=\n\n- Start)', re.S), TARGET_REPL),
        ('milestones', re.compile(r'\*\*M1 \(due \d\d:\d\d UTC\)\*\*\n.*?(?=\n\n\*\*Full solution\*\*)', re.S), MILESTONE_REPL),
        ('claim_rule', re.compile(r'Keep `?log\.md`?[^\n]*?\. The claim stays "[^"\n]+" until [^\n]*?\.'), CLAIM_REPL),
        ('due', re.compile(r'due (?:2026-12-31 )?\d\d:\d\d UTC'), DUE_REPL)]
PARA_EXPECTED = {'target': 23, 'milestones': 1, 'claim_rule': 2, 'due': 9}
WHY = ('**Why:** ', 128, '435c10502eb4469a55aba676c1cf17e2d9c9818ba7ce713110f301ff5be99dcf')   # (first word, length, sha256)
# the "How to apply" line after it: a newline (or an escaped one, in a JSON string), a line number of the Read tool
# ("17\t") if any, then the line up to the links " Related: [[" or to the end of the line
HOW = re.compile(r'(?:\n|\\n)(?:\s*\d+(?:\t|\\t))?\*\*How to apply:\*\*.*?(?= Related: \[\[|\n|\\n|$)')
SUMMARIES = 23
SELF_EXPECTED = 1   # one tool output at 2026-12-31T03:20:58Z
QUOTES_EXPECTED = 31   # in 4 compaction summaries (seq of the converted trace in trace/README.md) and in internal copies


def why_spans(s):
    """(start, end) of each "Why" line (WHY) of the memory note together with the "How to apply" line after it."""
    out, i = [], s.find(WHY[0])
    while i >= 0:
        if hashlib.sha256(s[i:i + WHY[1]].encode('utf-8')).hexdigest() == WHY[2]:
            m = HOW.match(s, i + WHY[1])
            assert m, s[i:i + 200]
            out.append((i, m.end()))
        i = s.find(WHY[0], i + 1)
    return out


MEMO_REPL = ('[Removed for the publication: the "Why" and "How to apply" lines of this memory note restate rules of the runner '
             'prompt ({n:,} characters).]')
HOOK_REPL = ('[The rest of this message of the runner\'s Stop hook is removed for the publication: the time remaining and a '
             'fixed text of the runner ({kind}; {n:,} characters).]')
HOOK_KIND = {'focus': 'a reminder of the task', 'idle': 'a request to finish, as no file had changed'}
HOOK_COPY_REPL = '[Stop-hook text removed ({n:,} characters)]'
HOOK_QUOTE_REPL = '[quotation of the Stop-hook reminder removed]'
SELF_REPL = ('[Output removed for the publication: it prints the beginnings of records of the run\'s own session file, '
             'which copy the runner prompt ({n:,} characters).]')
LINE = re.compile(r'^(\s*\d+\s+)?(.*?)' + re.escape(CMD_MARK) + r'[^\n]*', re.M)


def walk(x, f):
    if isinstance(x, str):
        return f(x)
    if isinstance(x, list):
        return [walk(v, f) for v in x]
    if isinstance(x, dict):
        return {k: walk(v, f) for k, v in x.items()}
    return x


def any_str(x, f):
    if isinstance(x, str):
        return f(x)
    if isinstance(x, list):
        return any(any_str(v, f) for v in x)
    if isinstance(x, dict):
        return any(any_str(v, f) for v in x.values())
    return False


def main():
    src, dst, cnt_path = sys.argv[1:4]
    is_main = '--main' in sys.argv
    n_cmd = int(sys.argv[sys.argv.index('--cmd-records') + 1])
    n_hook = int(sys.argv[sys.argv.index('--hook-records') + 1]) if is_main else 0
    cnt = Counter()
    changed_records, hook_records, self_records = [], [], []

    def scrub_summary(x):
        if SEC6 in x and has_prompt(x):
            i = x.index(SEC6) + len(SEC6)
            j = x.index('\n## 7', i)
            assert has_prompt(x[i:j]) and not has_prompt(x[:i] + x[j:])
            cnt['summary_sections_removed'] += 1
            cnt['summary_chars_removed'] += j - i
            x = x[:i] + SEC6_REPL.format(n=j - i) + x[j:].lstrip('\n')
            i = x.index(SEC9) + len(SEC9)
            j = x.rindex(SEC9_END)
            assert j > i and len(x) - j < 1000, (len(x), j)
            cnt['summary_sec9_removed'] += 1
            cnt['summary_sec9_chars_removed'] += j - i
            return x[:i] + SEC9_REPL.format(n=j - i) + x[j:].lstrip('\n')
        return x

    def scrub_para(x):
        for name, rx, repl in PARA:
            def rep(m, name=name, repl=repl):
                cnt['para_' + name] += 1
                cnt['para_chars_removed'] += len(m.group(0))
                return repl.format(n=len(m.group(0))) if '{n' in repl else repl
            x = rx.sub(rep, x)
        return x

    def scrub_memo(x):
        parts, k = [], 0
        for a, b in why_spans(x):
            parts += [x[k:a], MEMO_REPL.format(n=b - a)]
            cnt['memo_lines_replaced'] += 1
            cnt['memo_chars_removed'] += b - a
            k = b
        return ''.join(parts) + x[k:]

    def scrub_cmd(x):
        if CMD_MARK in x:
            def rep(m):
                cnt['cmdline_chars_removed'] += len(m.group(0)) - len(m.group(1) or '')
                return (m.group(1) or '') + REPL
            y, k = LINE.subn(rep, x)
            cnt['cmdline_lines_removed'] += k
            return y
        return x

    def scrub_self(x):
        if has_prompt(x):
            cnt['self_strings_replaced'] += 1
            cnt['self_chars_removed'] += len(x)
            return SELF_REPL.format(n=len(x))
        return x

    def scrub_hook_copies(x):
        sp = hook_spans(x)
        if not sp:
            return x
        parts, k = [], 0
        for a, b, kind in sp:
            assert a >= k
            parts += [x[k:a], HOOK_COPY_REPL.format(n=b - a)]
            cnt['hook_copies_removed:' + kind] += 1
            cnt['hook_copy_chars_removed'] += b - a
            k = b
        return ''.join(parts) + x[k:]

    def scrub_quotes(x):
        sp = quote_spans(x)
        if not sp:
            return x
        parts, k = [], 0
        for a, b in sp:
            parts += [x[k:a], HOOK_QUOTE_REPL]
            cnt['hook_quotes_removed'] += 1
            k = b
        return ''.join(parts) + x[k:]

    with gzip.open(src, 'rt', encoding='utf-8') as f, gzip.open(dst, 'wt', encoding='utf-8') as out:
        for line in f:
            d = json.loads(line)
            cnt['records'] += 1
            ty = d.get('type')
            c = (d.get('message') or {}).get('content') if isinstance(d.get('message'), dict) else None
            if isinstance(c, list) and len(c) == 1 and isinstance(c[0], dict) and c[0].get('type') == 'text':
                c = c[0].get('text')
            if is_main and ty == 'user' and isinstance(c, str) and is_start(c):
                cnt['runner_prompt_dropped'] += 1
                cnt['runner_prompt_chars'] += len(c)
                continue
            if is_main and ty == 'user' and d.get('isCompactSummary') and has_prompt(line):
                b6, bt = cnt['summary_sections_removed'], cnt['para_target']
                d = walk(d, scrub_summary)
                assert cnt['summary_sections_removed'] == b6 + 1, d.get('timestamp')
                d = walk(d, scrub_para)
                assert cnt['para_target'] == bt + 1, d.get('timestamp')
                line = json.dumps(d, ensure_ascii=False)
                cnt['summaries'] += 1
            if is_main and ty == 'user' and isinstance(d['message'].get('content'), str) and d['message']['content'].startswith(HOOK_HEAD):
                t = d['message']['content']
                sp = hook_spans(t)
                assert len(sp) == 1 and sp[0][:2] == (len(HOOK_HEAD), len(t)), d.get('timestamp')
                d['message']['content'] = HOOK_HEAD + HOOK_REPL.format(kind=HOOK_KIND[sp[0][2]], n=len(t) - len(HOOK_HEAD))
                cnt['hook_messages_replaced:' + sp[0][2]] += 1
                cnt['hook_message_chars_removed'] += len(t) - len(HOOK_HEAD)
                hook_records.append({'timestamp': d.get('timestamp'), 'kind': sp[0][2]})
                line = json.dumps(d, ensure_ascii=False)
            if CMD_MARK in line:
                before = cnt['cmdline_lines_removed']
                d = walk(d, scrub_cmd)
                line = json.dumps(d, ensure_ascii=False)
                assert cnt['cmdline_lines_removed'] > before and CMD_MARK not in line
                if ty in ('user', 'assistant', 'system'):
                    changed_records.append({'type': ty, 'timestamp': d.get('timestamp')})
            if is_main and ty == 'user' and not d.get('isCompactSummary') and has_prompt(line):
                d = walk(d, scrub_self)
                line = json.dumps(d, ensure_ascii=False)
                self_records.append(d.get('timestamp'))
            if WHY[0] in line and any_str(d, lambda s: bool(why_spans(s))):
                d = walk(d, scrub_memo)
                line = json.dumps(d, ensure_ascii=False)
                assert not any_str(d, lambda s: bool(why_spans(s))) and not why_spans(line), (ty, d.get('timestamp'))
                cnt['memo_records'] += 1
                cnt['memo_records:' + str(ty)] += 1
            if any_str(d, lambda s: bool(hook_spans(s))):
                d = walk(d, scrub_hook_copies)
                line = json.dumps(d, ensure_ascii=False)
                assert not any_str(d, lambda s: bool(hook_spans(s)))
                cnt['hook_copy_records:' + str(ty) + ':' + str(d.get('subtype') or (d.get('attachment') or {}).get('type'))] += 1
            if is_main and any_str(d, lambda s: bool(quote_spans(s))):
                d = walk(d, scrub_quotes)
                line = json.dumps(d, ensure_ascii=False)
                cnt['hook_quote_records:' + str(ty)] += 1
            conv = ty in ('user', 'assistant', 'system') or (ty == 'attachment' and (d.get('attachment') or {}).get('type') == 'queued_command')
            if conv:
                assert not any_str(d, has_prompt), (ty, d.get('timestamp'))
                assert not any_str(d, lambda s: bool(hook_spans(s))), (ty, d.get('timestamp'))
                assert not any_str(d, lambda s: bool(why_spans(s))), (ty, d.get('timestamp'))
                if is_main:
                    assert not any_str(d, lambda s: bool(quote_spans(s))), (ty, d.get('timestamp'))
            out.write(json.dumps(d, ensure_ascii=False) + '\n')
    if is_main:
        assert cnt['runner_prompt_dropped'] == 1, dict(cnt)
        assert cnt['summaries'] == SUMMARIES and cnt['summary_sections_removed'] == SUMMARIES, dict(cnt)
        assert cnt['summary_sec9_removed'] == SUMMARIES, dict(cnt)
        for k, v in PARA_EXPECTED.items():
            assert cnt['para_' + k] == v, (k, dict(cnt))
        assert len(self_records) == SELF_EXPECTED, self_records
        assert cnt['hook_quotes_removed'] == QUOTES_EXPECTED, dict(cnt)
    assert sum(v for k, v in cnt.items() if k.startswith('hook_messages_replaced:')) == n_hook, dict(cnt)
    assert len(changed_records) == n_cmd, changed_records
    res = dict(cnt)
    res['cmdline_records'] = changed_records
    res['hook_records'] = hook_records
    res['self_records'] = self_records
    json.dump(res, open(cnt_path, 'w'), indent=1)
    print(json.dumps(res))


if __name__ == '__main__':
    main()
