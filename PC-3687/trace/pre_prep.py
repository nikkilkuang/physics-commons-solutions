#!/usr/bin/env python3
"""Prepare one redacted Claude Code session file of the PC-3687 v2 run before runner/pctrace_prep.py.

  python3 -I pre_prep.py <redacted.jsonl.gz> <out.jsonl.gz> <counts.json> --w9 <hashes.json> --cmd-records N [--main]

No runner-prompt text is kept, verbatim or restated. So that this file holds none of the wording of the runner's
instructions, every passage is recognised by its place, by a generic pattern, or by the length and sha256 of a piece of
text, never by the text itself (as in the PC-4321 and PC-2878 packages).

1. (--main) Drop the runner prompt: the first user message of the main session is the task prompt of the runner, which
   is not published. The user record whose content is a string beginning with its opening sentence (length PROMPT_LEN,
   sha256 PROMPT_SHA256) is dropped (asserted: exactly one).
2. (--main) Compaction summaries (asserted: 16). (a) The body of section "## 6. All user messages", up to the heading
   "## 7", copies the runner prompt, the runner's resume messages and the Stop-hook messages: replaced by SEC6_REPL.
   (b) The opening paragraph of section "## 1. Primary Request and Intent" (up to the first empty line; it begins "The
   user") restates the runner prompt (the task as given, the budget and deadline, the milestones with their due times, the
   deliverables and the cadence of status.json): replaced by INTENT_REPL. The rest of section 1 (the run's state in the
   last summary) is kept. (c) In the rest of each summary, the deadline of the run, the due times of the two milestones
   and the status-file cadence of the prompt (HOURLY), and the names of two rules of the prompt where the summaries quote
   them (RULE_NAMES) are replaced by short markers; HOURLY and RULE_NAMES give the pieces by first word, length and sha256.
3. (--main) The runner's resume message (sent when the runner restarted the session after an API error; recognised by
   its length and sha256, RESUME) is replaced by RESUME_REPL in each of the 4 user messages that consist of it; afterwards
   it occurs in no record (asserted).
4. The runner's process command line: some process listings (ps) show the runner's own process `claude -p <message>
   <runner options>`. In every string value of every record, each line that contains CMD_MARK is replaced by CMD_REPL,
   keeping a leading process id if there is one (asserted: exactly N records of type user, assistant or system change).
5. The focus note of the stop hook: the runner's stop hook appends a focus note, read from a file of the runner, to its
   "Time remaining" message. Every copy of the note (length and sha256, FOCUS) in every string value is replaced by
   FOCUS_REPL; afterwards neither its first nor its last 40 characters (FOCUS_HEAD, FOCUS_TAIL) occur anywhere (asserted). The generic
   text of the hook messages (the time remaining and the general requests of the hook's template) is kept.
6. (--main) Memory notes: near its end the run wrote two memory notes (front matter "name: <note>") whose bodies restate
   the runner instructions (deadline, deliverables, rules of the prompt and of the tool environment). In every string
   value, the body of each note (after the closing '---' of its front matter, up to the end of the heredoc or of the
   string) is replaced by MEMO_REPL; the front matter is kept.
7. Remaining words of the runner's instructions: in every string value of the records that are converted (user,
   assistant, system, and attachments of type queued_command), every maximal run of words covered by 9-word windows of
   the runner's instruction files (the prompt, its template and the focus note) that do not occur in the public task.md
   is replaced by W9_REPL; if the run lies inside a passage in double quotes on one line, the whole quoted passage is
   replaced (the quotation marks are kept). The windows are given as sha256 only (--w9, made by make_w9.py from the instruction files,
   which are not published). Afterwards no such window is left in these records (asserted).
Afterwards (asserted on every record of type user, assistant, system or attachment): neither the opening sentence of
the runner prompt, nor its resume message, nor the focus note or its first or last 40 characters, nor the command-line
mark occurs. The other internal records (copies of API requests, queue and prompt-history records) are not converted
(trace_filter.py drops them). Every other record is copied unchanged (re-serialized as JSON).
"""
import gzip, hashlib, json, re, sys
from collections import Counter

PROMPT_LEN = 73   # the opening sentence of the runner prompt: its length and sha256 (UTF-8); same sentence as in PC-4321
PROMPT_SHA256 = 'e208916b5324dae28a066c0ec45dee5379f1fe9aa46e273fc40ca67d34ab8b48'
PROMPT_WORDS = 'You are '   # its first two words, where the search starts
RESUME = ('Your previous ', 269, '6c66b52bce7e264d44d63dc7d55255d0fb8c0d91d3186f6ec0463a4d87eb924f')   # (first words, length, sha256)
FOCUS = ('Work on ', 326, '8ea517fc0a84ba0c2d0f6678d1855e2702430926edcbb4744e0e53d00a15c77f')
FOCUS_HEAD = ('Work on ', 40, 'a5480e75967d922d62e157cb03a324ad6a8aff0d7fd21afbdfe0e1d688f51fb4')   # its first 40 characters
FOCUS_TAIL = ('uctio', 40, 'b3903977fb9aa2b045b26baa6d3805a907b7403ae5229b6c059d6e71a1f0958c')      # its last 40 characters
CMD_MARK = 'claude -p '
W = re.compile(r'\w+', re.U)

SEC6 = '## 6. All user messages'
SEC6_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: it copies the user '
             'messages of the session, that is, the runner prompt, the runner\'s resume messages and the Stop-hook messages, '
             'which are not published ({n:,} characters removed).]\n\n')
INTENT = '## 1. Primary Request and Intent\n\n'
INTENT_REPL = ('[Removed for the publication: the opening paragraph of this section restates the runner prompt, which is not '
               'published (the task as given, the budget and deadline, the milestones and their due times, the deliverables and '
               'how often status.json is updated) ({n:,} characters).]')
PARA = [('deadline', re.compile(r'deadline:? (?:\*\*)?\d{4}-\d\d-\d\d \d\d:\d\d(?: \(?UTC\)?)?(?:\*\*)?'), '[deadline removed]'),
        ('due', re.compile(r'\(?due (?:\d{4}-\d\d-\d\d )?\d\d:\d\d(?: UTC)?\)?|(?<=M[12] )by \d\d:\d\d(?: UTC)?'), '[due time removed]'),
]
HOURLY = [('(hourly', 13, 'a9e1a91620ae1d6e87821363b0b0118b94408202c1e94c0beea4e5be76b7783b'),   # the status-file cadence of the prompt where the summaries
          ('(hourly', 8, '44df60fa0744c8155e9f7644e5aa1bf853f4824c6d945509afbc4623f411fb8a'),          # restate it: (first word, length, sha256), replaced in this order
          ('at', 15, '9c63f3012836dc42907654ead745cd132ccd3ac5b87eaf7e5e60d8a6c542a210'),
          ('hourly', 11, 'b44dfbe08259f13c0ab967f9977fd0bd5868a7a5473bc520df9a58728e35e2ab')]
RULE_NAMES = [('no', 15, 'fa173cf3c0251e9a01f2e92250bc5f49299d9e945807be23497384e1f06aaf2a'),        # two rules of the prompt, quoted by name in the
              ('No', 15, '9b3d21cf9e9e8eac84913908dc0e57c69df22ff0a70fa0377f74942f15638f0a'),
              ('never', 23, '6dad69117fad484041945c533ea353a8db7b1ea940a7a0f61c11fd0c2b7c9465')]     # summaries: (first word, length, sha256)
RULE_REPL = '[runner-prompt wording removed]'
RESUME_REPL = ('[Message of the runner when it restarted the session automatically after an API error; removed for the '
               'publication, as it is runner text ({n} characters).]')
CMD_REPL = '[command line of the runner process removed: it holds the runner\'s message and options]'
FOCUS_REPL = '[focus note of the stop hook removed: it is part of the runner instructions, which are not published]'
MEMO_REPL = ('[Removed for the publication: the body of this memory note of the run restates the runner instructions (the '
             'deadline, the deliverables and rules of the runner prompt and of the tool environment) ({n:,} characters).]')
MEMO = re.compile(r'---\nname: [a-z0-9-]+\n(?:[^\n]*\n)*?---\n')   # front matter of a memory note
W9_REPL = '[words of the runner prompt removed]'
LINE = re.compile(r'^(\s*\d+\s+)?(.*?)' + re.escape(CMD_MARK) + r'[^\n]*', re.M)

src, dst, cnt_path = sys.argv[1:4]
main = '--main' in sys.argv
n_cmd = int(sys.argv[sys.argv.index('--cmd-records') + 1])
W9 = set(json.load(open(sys.argv[sys.argv.index('--w9') + 1]))['sha256'])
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
    if SEC6 not in x:
        return x
    i = x.index(SEC6) + len(SEC6)
    j = x.index('\n## 7', i)
    cnt['summary_sec6_removed'] += 1
    cnt['summary_sec6_chars'] += j - i
    x = x[:i] + SEC6_REPL.format(n=j - i) + x[j:].lstrip('\n')
    i = x.index(INTENT) + len(INTENT)
    j = x.index('\n\n', i)
    assert x[i:].startswith('The user'), x[i:i + 80]
    cnt['summary_intent_removed'] += 1
    cnt['summary_intent_chars'] += j - i
    x = x[:i] + INTENT_REPL.format(n=j - i) + x[j:]
    for name, rx, rep in PARA:
        def r(m, name=name, rep=rep):
            cnt['para:' + name] += 1
            return rep
        x = rx.sub(r, x)
    for piece in HOURLY:
        for i in reversed(find_all(x, piece)):
            a, b = i, i + piece[1]
            if (x[a].isalnum() and a > 0 and x[a - 1].isalnum()) or (x[b - 1].isalnum() and x[b:b + 1].isalnum()):
                continue   # whole words only
            x = x[:a] + RULE_REPL + x[b:]
            cnt['para:hourly'] += 1
    for piece in RULE_NAMES:
        for i in reversed(find_all(x, piece)):
            a, b = i, i + piece[1]
            if a > 0 and x[a - 1] == '"' and x[b:b + 1] == '"':
                a, b = a - 1, b + 1
            x = x[:a] + RULE_REPL + x[b:]
            cnt['para:rule_names'] += 1
    return x


def scrub_resume(x):
    if x.startswith(RESUME[0]) and len(x) == RESUME[1] and _sha(x) == RESUME[2]:
        cnt['resume_messages_replaced'] += 1
        return RESUME_REPL.format(n=len(x))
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
    out, last = [], 0
    for m in MEMO.finditer(x):
        if m.start() < last:
            continue
        a = m.end()
        e = x.find('\nE\n', a)
        b = e + 1 if e >= 0 else len(x)
        out += [x[last:a], MEMO_REPL.format(n=b - a) + ('\n' if e >= 0 else '')]
        cnt['memo_bodies_removed'] += 1
        cnt['memo_chars_removed'] += b - a
        last = b
    return ''.join(out) + x[last:] if out else x


def w9_runs(x):
    """character spans of the maximal runs of words covered by windows in W9"""
    ws = list(W.finditer(x))
    low = [m.group(0).lower() for m in ws]
    runs = []
    for i in range(len(ws) - 8):
        if _sha(' '.join(low[i:i + 9])) in W9:
            if runs and i <= runs[-1][1]:
                runs[-1][1] = i + 9
            else:
                runs.append([i, i + 9])
    return [(ws[a].start(), ws[b - 1].end(), b - a) for a, b in runs]


QOPEN, QCLOSE = '"\u201c', '"\u201d'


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
        if main and d.get('type') == 'user' and d.get('isCompactSummary'):
            before = cnt['summary_sec6_removed']
            d = walk(d, scrub_summary)
            assert cnt['summary_sec6_removed'] == before + 1, d.get('timestamp')
            cnt['summaries'] += 1
        if main and d.get('type') == 'user' and isinstance(c, str) and c.startswith(RESUME[0]):
            before = cnt['resume_messages_replaced']
            d = walk(d, scrub_resume)
            if cnt['resume_messages_replaced'] > before:
                cnt['resume_records'] += 1
        if CMD_MARK in line:
            before = cnt['cmdline_lines_removed']
            d = walk(d, scrub_cmd)
            assert cnt['cmdline_lines_removed'] > before
            if d.get('type') in ('user', 'assistant', 'system'):
                changed_cmd.append({'type': d.get('type'), 'timestamp': d.get('timestamp')})
        if FOCUS[0] in line:
            before = cnt['focus_notes_removed']
            d = walk(d, scrub_focus)
            if cnt['focus_notes_removed'] > before:
                key = d.get('type') + (':' + d['subtype'] if d.get('subtype') else '') + \
                    (':' + d['attachment'].get('type', '') if d.get('type') == 'attachment' else '')
                cnt['focus_records:' + key] += 1
                if d.get('type') == 'user':
                    focus_records.append(d.get('timestamp'))
        if main and 'name: ' in line:
            d = walk(d, scrub_memo)
        if converted(d):
            before = cnt['w9_runs_removed']
            d = walk(d, scrub_w9)
            if cnt['w9_runs_removed'] > before:
                w9_records.append({'type': d.get('type'), 'timestamp': d.get('timestamp'),
                                   'runs': cnt['w9_runs_removed'] - before})
        line = json.dumps(d, ensure_ascii=False)
        out.write(line + '\n')
        # checks on the records of types user, assistant, system and attachment (the other internal records, copies of
        # API requests, queue and prompt-history records, are dropped by trace_filter.py and not converted)
        if d.get('type') not in KEEP_TYPES:
            cnt['unchecked:' + str(d.get('type'))] += 1
            continue
        assert not has_prompt(line), (d.get('type'), d.get('timestamp'))
        assert CMD_MARK not in line
        for s in strings(d):
            assert not find_all(s, FOCUS), d.get('timestamp')
            assert not find_all(s, RESUME), d.get('timestamp')
            assert not find_all(s, FOCUS_HEAD) and not find_all(s, FOCUS_TAIL), d.get('timestamp')
            if converted(d):
                assert not w9_runs(s), (d.get('type'), d.get('timestamp'))
if main:
    assert cnt['runner_prompt_dropped'] == 1, dict(cnt)
    assert cnt['summaries'] == 16 and cnt['summary_sec6_removed'] == 16 and cnt['summary_intent_removed'] == 16, dict(cnt)
    assert cnt['resume_messages_replaced'] == 4, dict(cnt)
assert len(changed_cmd) == n_cmd, changed_cmd
res = dict(cnt)
res['cmdline_records'] = changed_cmd
res['focus_user_messages'] = focus_records
res['w9_records'] = w9_records
json.dump(res, open(cnt_path, 'w'), indent=1)
print(json.dumps({k: v for k, v in res.items() if k != 'w9_records'}))
