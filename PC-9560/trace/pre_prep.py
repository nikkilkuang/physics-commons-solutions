#!/usr/bin/env python3
"""Prepare one redacted Claude Code session file of the PC-9560 v2 run before runner/pctrace_prep.py.

  python3 -I pre_prep.py <redacted.jsonl.gz> <out.jsonl.gz> <counts.json> --w9 <hashes.json> [--main]

Adapted from the pre_prep.py of the PC-4933 package (which follows PC-3687, PC-4321 and PC-2878). No runner-prompt text is kept,
verbatim or restated. So that this file holds none of the wording of the runner's instructions, every passage is
recognised by its place, by a generic pattern, or by the length and sha256 of a piece of text, never by the text itself.

1. (--main) Drop the runner prompt: the first user message of the main session is the task prompt of the runner, which
   is not published. The user record whose content is a string beginning with its opening sentence (length PROMPT_LEN,
   sha256 PROMPT_SHA256) is dropped (asserted: exactly one).
2. Compaction summaries, in the main session (asserted: N_SUMMARIES) and in the subagent sessions that were compacted
   (one of them is a fork of the main agent, which carries over the main agent's messages, so that its summary also copies
   the runner prompt; the summaries of the other compacted subagents restate their briefs, and only those with the headings
   below are changed). (a) The body of section "## 6. All user messages", up to the
   heading "## 7", copies the runner prompt and the Stop-hook messages: replaced by SEC6_REPL. (b) The body of section
   "## 1. Primary Request and Intent", up to the heading "## 2", restates the runner prompt (in a subagent: its brief) (the task as given, the
   budget and deadline, the milestones and their due times, the target and the claim wording of the prompt, the cadence
   of status.json) and the standing notices of the tool environment: replaced by INTENT_REPL. The run's state is also in
   sections 7 to 9, which are kept. (c) In the rest of each summary (and in every subagent summary), the deadline of the
   run, due times, the status cadence of the prompt and clauses that restate its time budget are replaced by short markers
   (generic patterns PARA), and the name of one rule of the prompt where the summaries quote it (RULE_NAMES, by length and
   sha256) by RULE_REPL.
3. The runner's resume message (recognised by its length and sha256, RESUME, and by its first 60 characters,
   RESUME_HEAD) occurs nowhere (asserted; this run was not restarted).
4. The runner's process command line: some process listings (ps) show the runner's own process `claude -p <message>
   <runner options>`. In every string value of every record, each line that contains CMD_MARK is replaced by CMD_REPL,
   keeping a leading process id if there is one.
5. The focus note of the stop hook: the runner's stop hook appends a focus note, read from a file of the runner, to its
   "Time remaining" message. Every copy of the note (length and sha256, FOCUS) in every string value is replaced by
   FOCUS_REPL; afterwards neither its first nor its last 40 characters occur (asserted). The generic text of the hook
   messages (the time remaining and the general requests of the hook's template) is kept.
6. (--main) Memory notes: if the run wrote memory notes (front matter "---\\nname: <note>\\n...---\\n"); the body of the
   state note restates the runner instructions (this run wrote none; the step is kept and counts 0). In every string value, the body of each note (after its front matter, up
   to the end of the heredoc 'EOF', the front matter of the next note, or the end of the string) is replaced by
   MEMO_REPL; the front matter is kept.
7. Remaining words of the runner's instructions: in every string value of the records that are converted (user,
   assistant, system, and attachments of type queued_command), (a) every double-quoted passage on one line (at most 1500
   characters) that contains a 6-word window of the runner's instruction files (the prompt, its template and the focus
   note) that does not occur in the public task.md is replaced by W9_REPL inside the quotation marks (quotations of the
   prompt), (a') every 6-word window of these files inside a double-quoted passage of at most 300 characters that (a) did
   not pair (because of other quotation marks on the line) is replaced with the quotation, and (b) every maximal run of words covered by 9-word windows of these files that do not occur in task.md is
   replaced by W9_REPL (widened to the enclosing quotation, as in (a)). The windows are given as sha256 only (--w9, made
   by make_w9.py from the instruction files, which are not published). Afterwards no such 9-word window is left in
   these records (asserted).
8. A mistaken placeholder arXiv identifier (PLACEHOLDER_ID; it names no paper, the run's log says so) is replaced by
   PLACEHOLDER_REPL in every string value of every record.
Afterwards (asserted on every record of type user, assistant, system or attachment): neither the opening sentence of
the runner prompt, nor its resume message, nor the focus note or its first or last 40 characters, nor the command-line
mark occurs. The other internal records are not converted (trace_filter.py drops them). Every other record is copied
unchanged (re-serialized as JSON).
"""
import gzip, hashlib, json, re, sys
from collections import Counter

PROMPT_LEN = 73   # the opening sentence of the runner prompt: its length and sha256 (UTF-8); same sentence as in PC-4933
PROMPT_SHA256 = 'e208916b5324dae28a066c0ec45dee5379f1fe9aa46e273fc40ca67d34ab8b48'
PROMPT_WORDS = 'You are '   # its first two words, where the search starts
RESUME = ('Your previous ', 269, '5fe09335706f08e46209d7638c2caa09a68babeb655ca9b94f1026aff5535552')   # (first words, length, sha256)
RESUME_HEAD = ('Your previous ', 60, '38e0146c4aa122bafa463f2e334e3d5587f9c0a80f5f92d7240c847516bbe262')   # its first 60 characters (the same for every deadline)
FOCUS = ('Work on ', 225, '11414b5c12f3b4978c323fd9e58d5181f2f737648eeac4250f0f2ef9ef60f5e8')
FOCUS_HEAD = ('Work on ', 40, 'a5480e75967d922d62e157cb03a324ad6a8aff0d7fd21afbdfe0e1d688f51fb4')   # its first 40 characters
FOCUS_TAIL = ('uctio', 40, 'b3903977fb9aa2b045b26baa6d3805a907b7403ae5229b6c059d6e71a1f0958c')      # its last 40 characters
CMD_MARK = 'claude -p '
N_SUMMARIES = 45
W = re.compile(r'\w+', re.U)

SEC6 = '## 6. All user messages'
SEC6_REPL_SUB = ('\n\n[The body of this section of the compaction summary is removed for the publication: it copies the user '
                 'messages of this subagent session (its brief, which is also its first message in this record; in a fork of the '
                 'main agent also the messages carried over from the main session, among them the runner prompt, which is not '
                 'published) ({n:,} characters removed).]\n\n')
SEC6_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: it copies the user '
             'messages of the session, that is, the runner prompt and the Stop-hook messages, which are not published '
             '({n:,} characters removed).]\n\n')
INTENT = '## 1. Primary Request and Intent'
INTENT_REPL_SUB = ('\n\n[The body of this section of the compaction summary is removed for the publication: it restates the task '
                   'as given to this subagent (its brief; in a fork of the main agent also the runner prompt, which is not '
                   'published); the state of the work is also given in sections 7 to 9 ({n:,} characters removed).]\n\n')
INTENT_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: it restates the runner '
               'prompt, which is not published (the task as given, the budget and deadline, the milestones, the target and '
               'deliverables, how often status.json is updated), and standing notices of the tool environment; the state of '
               'the work is also given in sections 7 to 9 ({n:,} characters removed).]\n\n')
PARA = [('deadline', re.compile(r'[Dd]eadline:?\s*(?:\*\*)?\d{4}-\d\d-\d\d[ T]\d\d:\d\d(?::\d\d)?Z?(?: ?\(?UTC\)?)?(?:\*\*)?'),
         '[deadline removed]'),
        ('due', re.compile(r'\(?\bdue (?:by |at )?(?:about |~)?(?:\d{4}-\d\d-\d\d[ T])?\d\d:\d\d(?::\d\d)?Z?(?: UTC)?'
                           r'(?:,? (?:Dec|Jan) \d\d?)?\)?'), '[due time removed]'),
        ('hourly', re.compile(r'(?i)\b(?:(?:and|then) )?(?:at least )?hourly\b'), '[cadence removed]'),
        # clauses that restate the time budget of the runner prompt (generic pattern, no prompt wording)
        ('budget', re.compile(r'[^.\n;]*(?:before the deadline is allowed|allowed before the deadline|stop hook reports the remaining '
                              r'time|whole budget|brief says never|stop hook may fire again)[^.\n;)]*'), ' [restatement of the runner prompt removed]')]
RULE_NAMES = [('no', 15, 'fa173cf3c0251e9a01f2e92250bc5f49299d9e945807be23497384e1f06aaf2a'),   # the name of a rule of the prompt, quoted
              ('No', 15, '9b3d21cf9e9e8eac84913908dc0e57c69df22ff0a70fa0377f74942f15638f0a')]   # by the summaries (first word, length, sha256)
RULE_REPL = '[runner-prompt wording removed]'
RESUME_REPL = '[Message of the runner at a restart; removed for the publication ({n} characters).]'
CMD_REPL = '[command line of the runner process removed: it holds the runner\'s message and options]'
FOCUS_REPL = '[focus note of the stop hook removed: it is part of the runner instructions, which are not published]'
MEMO_REPL = ('[Removed for the publication: the body of this memory note of the run ({n:,} characters); the state note '
             'restates the runner instructions.]')
MEMO = re.compile(r'---\nname: [a-z0-9-]+\n(?:[^\n]*\n)*?---\n')   # front matter of a memory note
W9_REPL = '[words of the runner prompt removed]'
PLACEHOLDER_ID = '2604.00000'
PLACEHOLDER_REPL = '[placeholder id]'
LINE = re.compile(r'^(\s*\d+\s+)?(.*?)' + re.escape(CMD_MARK) + r'[^\n]*', re.M)

src, dst, cnt_path = sys.argv[1:4]
main = '--main' in sys.argv
WIN = json.load(open(sys.argv[sys.argv.index('--w9') + 1]))
W9 = set(WIN['sha256'])
W6 = set(WIN['sha256_w6'])
cnt = Counter()
changed_cmd, focus_records, w9_records = [], [], []


def _sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def is_start(s):
    return _sha(s[:PROMPT_LEN]) == PROMPT_SHA256


def find_all(s, piece):
    """start positions of the piece (first words, length, sha256) in s"""
    w, n, h = piece
    out, i = [], s.find(w)
    while i >= 0:
        if _sha(s[i:i + n]) == h:
            out.append(i)
        i = s.find(w, i + 1)
    return out


def has_prompt(s):
    i = s.find(PROMPT_WORDS)
    while i >= 0:
        if is_start(s[i:]):
            return True
        i = s.find(PROMPT_WORDS, i + 1)
    return False


def walk(x, f):
    if isinstance(x, str):
        return f(x)
    if isinstance(x, list):
        return [walk(v, f) for v in x]
    if isinstance(x, dict):
        return {k: walk(v, f) for k, v in x.items()}
    return x


def strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, list):
        for v in x:
            yield from strings(v)
    elif isinstance(x, dict):
        for v in x.values():
            yield from strings(v)


def scrub_summary(x):
    if SEC6 in x:
        i = x.index(SEC6) + len(SEC6)
        j = x.index('\n## 7', i)
        cnt['summary_sec6_removed'] += 1
        cnt['summary_sec6_chars'] += j - i
        x = x[:i] + (SEC6_REPL if main else SEC6_REPL_SUB).format(n=j - i) + x[j:].lstrip('\n')
        i = x.index(INTENT) + len(INTENT)
        j = x.index('\n## 2', i)
        cnt['summary_intent_removed'] += 1
        cnt['summary_intent_chars'] += j - i
        x = x[:i] + (INTENT_REPL if main else INTENT_REPL_SUB).format(n=j - i) + x[j:].lstrip('\n')
    elif len(x) < 2000:
        return x
    for name, rx, rep in PARA:
        def r(m, name=name, rep=rep):
            cnt['para:' + name] += 1
            return rep
        x = rx.sub(r, x)
    for piece in RULE_NAMES:
        pos = find_all(x, piece)
        for i in reversed(pos):
            x = x[:i] + RULE_REPL + x[i + piece[1]:]
        cnt['para:rule_names'] += len(pos)
    return x


def scrub_cmd(x):
    if CMD_MARK in x:
        def rep(m):
            cnt['cmdline_chars_removed'] += len(m.group(0)) - len(m.group(1) or '')
            return (m.group(1) or '') + CMD_REPL
        y, k = LINE.subn(rep, x)
        cnt['cmdline_lines_removed'] += k
        return y
    return x


def scrub_focus(x):
    pos = find_all(x, FOCUS)
    if not pos:
        return x
    out, last = [], 0
    for i in pos:
        out += [x[last:i], FOCUS_REPL]
        last = i + FOCUS[1]
    cnt['focus_notes_removed'] += len(pos)
    return ''.join(out) + x[last:]


def scrub_memo(x):
    ms = list(MEMO.finditer(x))
    if not ms:
        return x
    out, last = [], 0
    for k, m in enumerate(ms):
        if m.start() < last:
            continue
        a = m.end()
        ends = [len(x)]
        e = x.find('\nEOF\n', a)
        if e >= 0:
            ends.append(e + 1)
        if k + 1 < len(ms):
            ends.append(ms[k + 1].start())
        b = min(ends)
        out += [x[last:a], MEMO_REPL.format(n=b - a) + ('\n' if b > a and x[b - 1] == '\n' else '')]
        cnt['memo_bodies_removed'] += 1
        cnt['memo_chars_removed'] += b - a
        last = b
    return ''.join(out) + x[last:]


def windows(x, k, H):
    """character spans of the maximal runs of words covered by k-word windows in H"""
    ws = list(W.finditer(x))
    low = [m.group(0).lower() for m in ws]
    runs = []
    for i in range(len(ws) - k + 1):
        if _sha(' '.join(low[i:i + k])) in H:
            if runs and i <= runs[-1][1]:
                runs[-1][1] = i + k
            else:
                runs.append([i, i + k])
    return [(ws[a].start(), ws[b - 1].end(), b - a) for a, b in runs]


def w9_runs(x):
    return windows(x, 9, W9)


QOPEN, QCLOSE = '"\u201c', '"\u201d'
QUOTE = re.compile(r'["\u201c]([^"\u201c\u201d\n]{20,1500})["\u201d]')


def quoted(x, a, b):
    """(a', b') = the inside of the double-quoted passage on the same line that contains x[a:b], if there is one (at most
    1500 characters, no other quotation mark inside); else (a, b)"""
    i = max(x.rfind(q, 0, a) for q in QOPEN)
    j = min([k for k in (x.find(q, b) for q in QCLOSE) if k >= 0] or [-1])
    if i < 0 or j < 0 or j - i > 1500 or '\n' in x[i:a] or '\n' in x[b:j]:
        return a, b
    if any(q in x[i + 1:a] + x[b:j] for q in QOPEN + QCLOSE):
        return a, b
    return i + 1, j


def scrub_quotes(x):
    """(7a) quoted passages that contain a 6-word window of the instructions (not in task.md)"""
    if len(x) < 30 or '"' not in x and '\u201c' not in x:
        return x
    out, last, k = [], 0, 0
    for m in QUOTE.finditer(x):
        if windows(m.group(1), 6, W6):
            out += [x[last:m.start(1)], W9_REPL]
            last = m.end(1)
            k += 1
            cnt['quote6_words_removed'] += len(W.findall(m.group(1)))
    if not k:
        return x
    cnt['quote6_removed'] += k
    return ''.join(out) + x[last:]


def scrub_quotes_b(x):
    """(7a') 6-word windows of the instructions (not in task.md) inside a double-quoted passage on one line of at most 300
    characters that scrub_quotes did not pair (quotation marks elsewhere on the line)"""
    if len(x) < 30 or '"' not in x and '\u201c' not in x:
        return x
    sp = windows(x, 6, W6)
    ex = []
    for a, b, k in sp:
        a2, b2 = quoted(x, a, b)
        if (a2, b2) == (a, b) or b2 - a2 > 300 or x[a2:b2] == W9_REPL:
            continue
        if ex and a2 <= ex[-1][1]:
            ex[-1] = (ex[-1][0], max(b2, ex[-1][1]))
        else:
            ex.append((a2, b2))
    if not ex:
        return x
    out, last = [], 0
    for a, b in ex:
        out += [x[last:a], W9_REPL]
        cnt['quote6b_removed'] += 1
        cnt['quote6b_words_removed'] += len(W.findall(x[a:b]))
        last = b
    return ''.join(out) + x[last:]


def scrub_w9(x):
    if len(x) < 30:
        return x
    sp = w9_runs(x)
    if not sp:
        return x
    ex = []
    for a, b, k in sp:
        a2, b2 = quoted(x, a, b)
        cnt['w9_quotes_widened'] += (a2, b2) != (a, b)
        if ex and a2 <= ex[-1][1]:
            ex[-1] = (ex[-1][0], max(b2, ex[-1][1]), ex[-1][2] + k)
        else:
            ex.append((a2, b2, k))
    out, last = [], 0
    for a, b, k in ex:
        out += [x[last:a], W9_REPL]
        cnt['w9_runs_removed'] += 1
        cnt['w9_words_removed'] += k
        cnt['w9_chars_removed'] += b - a
        last = b
    return ''.join(out) + x[last:]


KEEP_TYPES = ('user', 'assistant', 'system', 'attachment')


def converted(d):
    return d.get('type') in ('user', 'assistant', 'system') or \
        (d.get('type') == 'attachment' and (d.get('attachment') or {}).get('type') == 'queued_command')


def rtype(d):
    return d.get('type') + (':' + d['subtype'] if d.get('subtype') else '') + \
        (':' + d['attachment'].get('type', '') if d.get('type') == 'attachment' else '')


with gzip.open(src, 'rt', encoding='utf-8') as f, gzip.open(dst, 'wt', encoding='utf-8') as out:
    for line in f:
        d = json.loads(line)
        cnt['records'] += 1
        c = (d.get('message') or {}).get('content') if isinstance(d.get('message'), dict) else None
        if isinstance(c, list) and len(c) == 1 and isinstance(c[0], dict) and c[0].get('type') == 'text':
            c = c[0].get('text')
        if main and d.get('type') == 'user' and isinstance(c, str) and is_start(c):
            cnt['runner_prompt_dropped'] += 1
            cnt['runner_prompt_chars'] += len(c)
            continue
        if d.get('type') == 'user' and d.get('isCompactSummary'):
            before = cnt['summary_sec6_removed']
            d = walk(d, scrub_summary)
            if main:
                assert cnt['summary_sec6_removed'] == before + 1, d.get('timestamp')
            elif cnt['summary_sec6_removed'] == before:
                cnt['summaries_other_format'] += 1   # a subagent summary without these headings (it restates the brief)
            cnt['summaries'] += 1
        s = json.dumps(d, ensure_ascii=False)
        if CMD_MARK in s:
            before = cnt['cmdline_lines_removed']
            d = walk(d, scrub_cmd)
            assert cnt['cmdline_lines_removed'] > before
            if d.get('type') in ('user', 'assistant', 'system'):
                changed_cmd.append({'type': d.get('type'), 'timestamp': d.get('timestamp')})
            else:
                cnt['cmd_records_other:' + rtype(d)] += 1
        if FOCUS[0] in s:
            before = cnt['focus_notes_removed']
            d = walk(d, scrub_focus)
            if cnt['focus_notes_removed'] > before:
                cnt['focus_records:' + rtype(d)] += 1
                if d.get('type') == 'user':
                    focus_records.append(d.get('timestamp'))
        if main and 'name: ' in s:
            d = walk(d, scrub_memo)
        if converted(d):
            before = cnt['w9_runs_removed'] + cnt['quote6_removed']
            before += cnt['quote6b_removed']
            d = walk(d, scrub_quotes)
            d = walk(d, scrub_quotes_b)
            d = walk(d, scrub_w9)
            if cnt['w9_runs_removed'] + cnt['quote6_removed'] + cnt['quote6b_removed'] > before:
                w9_records.append({'type': d.get('type'), 'timestamp': d.get('timestamp'),
                                   'runs': cnt['w9_runs_removed'] + cnt['quote6_removed'] + cnt['quote6b_removed'] - before})
        if PLACEHOLDER_ID in json.dumps(d, ensure_ascii=False):
            def ph(x):
                cnt['placeholder_id'] += x.count(PLACEHOLDER_ID)
                return x.replace(PLACEHOLDER_ID, PLACEHOLDER_REPL)
            d = walk(d, ph)
        line = json.dumps(d, ensure_ascii=False)
        assert PLACEHOLDER_ID not in line
        out.write(line + '\n')
        if d.get('type') not in KEEP_TYPES:
            cnt['unchecked:' + str(d.get('type'))] += 1
            continue
        assert not has_prompt(line), (d.get('type'), d.get('timestamp'))
        assert CMD_MARK not in line
        for st in strings(d):
            assert not find_all(st, FOCUS), d.get('timestamp')
            assert not find_all(st, RESUME) and not find_all(st, RESUME_HEAD), d.get('timestamp')
            assert not find_all(st, FOCUS_HEAD) and not find_all(st, FOCUS_TAIL), d.get('timestamp')
            if converted(d):
                assert not w9_runs(st), (d.get('type'), d.get('timestamp'))
if main:
    assert cnt['runner_prompt_dropped'] == 1, dict(cnt)
    assert cnt['summaries'] == N_SUMMARIES and cnt['summary_sec6_removed'] == N_SUMMARIES \
        and cnt['summary_intent_removed'] == N_SUMMARIES, dict(cnt)
res = dict(cnt)
res['cmdline_records'] = changed_cmd
res['focus_user_messages'] = focus_records
res['w9_records'] = w9_records
json.dump(res, open(cnt_path, 'w'), indent=1)
print(json.dumps({k: v for k, v in res.items() if k not in ('w9_records', 'cmdline_records')}))
