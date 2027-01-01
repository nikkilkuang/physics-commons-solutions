#!/usr/bin/env python3
"""Prepare one redacted Claude Code session file of the PC-8758 v2 run before runner/pctrace_prep.py.

  python3 -I pre_prep.py <redacted.jsonl.gz> <out.jsonl.gz> <counts.json> --w9 <hashes.json> [--main]

Copied from the pre_prep.py of the PC-4933 package (which follows PC-3687, PC-4321 and PC-2878); only the constants of
this run (focus note, number of summaries, heading of section 6) are changed. No runner-prompt text is kept,
verbatim or restated. So that this file holds none of the wording of the runner's instructions, every passage is
recognised by its place, by a generic pattern, or by the length and sha256 of a piece of text, never by the text itself.

1. (--main) Drop the runner prompt: the first user message of the main session is the task prompt of the runner, which
   is not published. The user record whose content is a string beginning with its opening sentence (length PROMPT_LEN,
   sha256 PROMPT_SHA256) is dropped (asserted: exactly one).
2. (--main) Compaction summaries (asserted: N_SUMMARIES). (a) The body of section "## 6. All User Messages", up to the
   heading "## 7", copies the runner prompt and the Stop-hook messages: replaced by SEC6_REPL. (b) The body of section
   "## 1. Primary Request and Intent", up to the heading "## 2", restates the runner prompt (the task as given, the
   budget and deadline, the milestones and their due times, the target and the claim wording of the prompt, the cadence
   of status.json) and the standing notices of the tool environment: replaced by INTENT_REPL. The run's state is also in
   sections 7 to 9, which are kept. (c) In the rest of each summary, the deadline of the run, due times and the status
   cadence of the prompt are replaced by short markers (generic patterns PARA, case-insensitive).
3. The runner's resume message (recognised by its length and sha256, RESUME) occurs nowhere (asserted; this run was not
   restarted).
4. The runner's process command line: some process listings (ps) show the runner's own process `claude -p <message>
   <runner options>`. In every string value of every record, each line that contains CMD_MARK is replaced by CMD_REPL,
   keeping a leading process id if there is one.
5. The focus note of the stop hook: the runner's stop hook appends a focus note, read from a file of the runner, to its
   "Time remaining" message. Every copy of the note (length and sha256, FOCUS) in every string value is replaced by
   FOCUS_REPL; afterwards neither its first nor its last 40 characters occur (asserted). The generic text of the hook
   messages (the time remaining and the general requests of the hook's template) is kept.
6. Memory notes: the run wrote memory notes (front matter "---\\nname: <note>\\n...---\\n"); the body of the
   state note restates the runner instructions. In every string value, the body of each note (after its front matter, up
   to the end of the heredoc 'EOF', the front matter of the next note, or the end of the string) is replaced by
   MEMO_REPL; the front matter is kept.
7. Remaining words of the runner's instructions: in every string value of the records that are converted (user,
   assistant, system, and attachments of type queued_command), (a) every double-quoted passage on one line (at most 1500
   characters) that contains a 6-word window of the runner's instruction files (the prompt, its template and the focus
   note) that does not occur in the public task.md is replaced by W9_REPL inside the quotation marks (quotations of the
   prompt), and (b) every maximal run of words covered by 9-word windows of these files that do not occur in task.md is
   replaced by W9_REPL (widened to the enclosing quotation, as in (a)). The windows are given as sha256 only (--w9, made
   by make_w9.py from the instruction files, which are not published). Afterwards no such 9-word window is left in
   these records (asserted).
8. (PC-8758) Compaction summaries, main and subagents: after 2 (which now also applies to the summaries of the
   subagents), every sentence of a summary (up to a line break or a full stop, semicolon, question or exclamation mark
   followed by a space) that contains a 4-word window of the instruction files that is not in task.md (without windows
   with a digit or a non-ASCII letter and without a few generic windows that also describe the run's own files), or one
   of two short phrases of the instructions, is replaced by SENT_REPL (hashes in --w9 as for 7).
9. (PC-8758) Memory notes, main and subagents: 6 now also applies to the subagents, and the tool result of every tool call
   whose input names a file in the memory folder of the session (".claude/projects/.../memory/") is replaced by
   MEMO_READ_REPL (the agents read the state note back with cat and tail).
10. (PC-8758) The run's restatement of its aims: the paragraph below the heading "Exact target" of the run's plan.md,
   wherever the plan is shown or written (up to the next heading or blank line), is replaced by TARGET_REPL. (Audit 2)
   Also without its heading (a printout that starts inside the paragraph): every sentence with a 6-word window of one
   of the paragraph's sentences (given as sha256 in --w9, key sha256_target; windows that occur in task.md or in the
   shipped files outside trace/ are not used), within its line, is replaced, consecutive ones together, by TARGET_REPL;
   a lone 6-word window (one sentence, no other window) is taken as the run's own wording and kept.
11. (PC-8758) Lines (bullets, paragraphs) or sentences of the run's own text that note its tool environment (those with
   one of a few 2- and 3-word phrases, given as sha256 in --w9, key sha256_env, each with its unit) are replaced by
   ENV_REPL; due times of the milestones in
   status.json ("due": "<time>", also in Python's quoting) and in the run's texts (pattern PARA 'due') by
   "[due time removed]", and the label of an intermediate step with its due time (a label followed by "(HH:MM UTC)", pattern MSDUE) by
   MSDUE_REPL; the cadence (pattern PARA 'hourly') also outside the summaries.
12. (PC-8758, audit 1) The run's restatements of rules of its instructions (a few phrases of 3 to 7 words, given as
   sha256 in --w9, key sha256_rule) are replaced by RULE_REPL, in every converted record.
Afterwards (asserted on every record of type user, assistant, system or attachment): neither the opening sentence of
the runner prompt, nor its resume message, nor the focus note or its first or last 40 characters, nor the command-line
mark occurs. The other internal records are not converted (trace_filter.py drops them). Every other record is copied
unchanged (re-serialized as JSON).
"""
import gzip, hashlib, json, re, sys
from collections import Counter

PROMPT_LEN = 73   # the opening sentence of the runner prompt: its length and sha256 (UTF-8); same sentence as in PC-3687 and PC-4933
PROMPT_SHA256 = 'e208916b5324dae28a066c0ec45dee5379f1fe9aa46e273fc40ca67d34ab8b48'
PROMPT_WORDS = 'You are '   # its first two words, where the search starts
RESUME = ('Your previous ', 269, '6c66b52bce7e264d44d63dc7d55255d0fb8c0d91d3186f6ec0463a4d87eb924f')   # (first words, length, sha256)
FOCUS = ('Work on ', 295, '1ade02d1345465f8c5c6f0a16eca52d3ac13223a43725847612c46f5acd8fe6c')
FOCUS_HEAD = ('Work on ', 40, 'a5480e75967d922d62e157cb03a324ad6a8aff0d7fd21afbdfe0e1d688f51fb4')   # its first 40 characters
FOCUS_TAIL = ('uctio', 40, 'b3903977fb9aa2b045b26baa6d3805a907b7403ae5229b6c059d6e71a1f0958c')      # its last 40 characters
CMD_MARK = 'claude -p '
N_SUMMARIES = 30
W = re.compile(r'\w+', re.U)

SEC6 = '## 6. All User Messages'
SEC6_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: it copies the user '
             'messages of the session, that is, the runner prompt and the Stop-hook messages, which are not published '
             '({n:,} characters removed).]\n\n')
INTENT = '## 1. Primary Request and Intent'
INTENT_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: it restates the runner '
               'prompt, which is not published (the task as given, the budget and deadline, the milestones, the target and '
               'deliverables, how often status.json is updated), and standing notices of the tool environment; the state of '
               'the work is also given in sections 7 to 9 ({n:,} characters removed).]\n\n')
PARA = [('deadline', re.compile(r'[Dd]eadline:?\s*(?:\*\*)?\d{4}-\d\d-\d\d[ T]\d\d:\d\d(?::\d\d)?Z?(?: ?\(?UTC\)?)?(?:\*\*)?'),
         '[deadline removed]'),
        ('due', re.compile(r'\(?\bdue (?:by |at )?(?:about |\u2248 ?|~ ?)?(?:\d{4}-\d\d-\d\d[ T])?\d\d:\d\d(?::\d\d)?Z?(?: UTC)?\)?', re.I),
         '[due time removed]'),
        ('hourly', re.compile(r'\b(?:(?:and|then) )?(?:at least )?hourly\b', re.I), '[cadence removed]')]
MSDUE = re.compile(r'\bM[12]\s*\(\d\d:\d\d UTC\)')
MSDUE_REPL = '[label and due time of an intermediate step removed]'
RULE_REPL = "[words removed for the publication: a reference to the run's instructions]"
RESUME_REPL = '[Message of the runner at a restart; removed for the publication ({n} characters).]'
CMD_REPL = '[command line of the runner process removed: it holds the runner\'s message and options]'
FOCUS_REPL = '[focus note of the stop hook removed: it is part of the runner instructions, which are not published]'
MEMO_REPL = ('[Removed for the publication: the body of this memory note of the run ({n:,} characters); the state note '
             'restates the runner instructions.]')
MEMO = re.compile(r'---\nname: [a-z0-9-]+\n(?:[^\n]*\n)*?---\n')   # front matter of a memory note
W9_REPL = '[words of the runner prompt removed]'
SENT_REPL = '[sentence removed for the publication: it restates the runner instructions]'
MEMO_READ_REPL = ('[Output removed for the publication: it shows a memory note of the run, which restates the runner '
                  'instructions.]')
TARGET_REPL = ("[Removed for the publication: the run's restatement of the aims set in its instructions; the question "
               "itself is in task.md.]")
ENV_REPL = '[words removed for the publication: a note on the tool environment of the run]'
NL = r'(?:\n|\\n)'
TARGET = re.compile(r'(#+ *Exact target[^\n\\]*' + NL + r')(.*?)(?=' + NL + r'[ \t]*(?:\d+[-:\t][ \t]*)?#|' + NL +
                    r'[ \t]*(?:\d+[-:\t])?[ \t]*' + NL + r'|\Z)', re.S)
DUEJ = re.compile(r'(\\?["\']due\\?["\']:\s*\\?["\'])\d{4}-\d\d-\d\dT\d\d:\d\d(?::\d\d)?Z?(?=\\?["\'])')
MEMDIR = re.compile(r'\.claude/projects/[^\s\'"]*/memory/')
LINE = re.compile(r'^(\s*\d+\s+)?(.*?)' + re.escape(CMD_MARK) + r'[^\n]*', re.M)

src, dst, cnt_path = sys.argv[1:4]
main = '--main' in sys.argv
WIN = json.load(open(sys.argv[sys.argv.index('--w9') + 1]))
W9 = set(WIN['sha256'])
W6 = set(WIN['sha256_w6'])
W4 = set(WIN['sha256_w4'])
WX = {k: {h for n, h in WIN['sha256_extra'] if n == k} for k in (2, 3)}
WE = {(u, k): {h for n, h, v in WIN['sha256_env'] if n == k and v == u} for u in ('line', 'sentence') for k in (2, 3)}
WT = set(WIN['sha256_target'])
KT = WIN['target_k']
WR = {}
for n, h in WIN['sha256_rule']:
    WR.setdefault(n, set()).add(h)
mem_ids = set()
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
    # the main session writes "## 6. All User Messages"; the subagents also "## 6. All user messages" and "6. All user messages:"
    m6 = re.search(r'\n(?:## )?6\. All [Uu]ser [Mm]essages:?', x)
    if m6 is None:
        return x
    i = m6.end()
    j = re.compile(r'\n(?:## )?7\. ').search(x, i).start()
    cnt['summary_sec6_removed'] += 1
    cnt['summary_sec6_chars'] += j - i
    x = x[:i] + SEC6_REPL.format(n=j - i) + x[j:].lstrip('\n')
    m1 = re.search(r'\n?(?:## )?1\. Primary Request and Intent:?', x)
    i = m1.end()
    j = re.compile(r'\n(?:## )?2\. ').search(x, i).start()
    cnt['summary_intent_removed'] += 1
    cnt['summary_intent_chars'] += j - i
    x = x[:i] + INTENT_REPL.format(n=j - i) + x[j:].lstrip('\n')
    for name, rx, rep in PARA:
        def r(m, name=name, rep=rep):
            cnt['para:' + name] += 1
            return keep_paren(m, rep)
        x = rx.sub(r, x)
    return x


def keep_paren(m, rep):
    """the marker, with the opening parenthesis kept if the match took it but not the closing one"""
    s = m.group(0)
    return '(' + rep if s.startswith('(') and not s.endswith(')') else rep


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


BOUND = ('\n', '. ', '; ', '? ', '! ')
LBOUND = ('\n', '\\n')


def sentence(x, a, b):
    """span of the sentence of x that contains x[a:b]"""
    s = 0
    for p in BOUND:
        k = x.rfind(p, 0, a)
        if k >= 0:
            s = max(s, k + len(p))
    e = len(x)
    for p in BOUND:
        k = x.find(p, b)
        if k >= 0:
            e = min(e, k + (0 if p == '\n' else 1))
    return s, e


def line_span(x, a, b):
    """span of the line (up to a line break, or a written \\n in escaped text) of x that contains x[a:b]"""
    s = max([0] + [x.rfind(p, 0, a) + len(p) for p in LBOUND if x.rfind(p, 0, a) >= 0])
    e = min([len(x)] + [x.find(p, b) for p in LBOUND if x.find(p, b) >= 0])
    return s, e


def replace_sentences(x, spans, rep, key, unit=None):
    ex = []
    for a, b in sorted((unit or sentence)(x, a, b) for a, b in spans):
        if ex and a <= ex[-1][1]:
            ex[-1] = (ex[-1][0], max(b, ex[-1][1]))
        else:
            ex.append((a, b))
    out, last = [], 0
    for a, b in ex:
        out += [x[last:a], rep]
        cnt[key] += 1
        cnt[key + '_chars'] += b - a
        last = b
    return ''.join(out) + x[last:]


def scrub_sum_sent(x):
    """(8) sentences of a compaction summary with a 4-word window (or a short phrase) of the instructions"""
    sp = [(a, b) for a, b, _ in windows(x, 4, W4)]
    for k in (2, 3):
        sp += [(a, b) for a, b, _ in windows(x, k, WX[k])]
    return replace_sentences(x, sp, SENT_REPL, 'summary_sentences_removed') if sp else x


def target_groups(x):
    """spans of the sentences (each within its line) with a target window, consecutive ones together; a group whose
    windows cover only 6 words (one window) is the run's own wording, not a printout of the paragraph"""
    ex = []
    for a, b, n in windows(x, KT, WT):
        (a, b), (la, lb) = sentence(x, a, b), line_span(x, a, b)
        a, b = max(a, la), min(b, lb)                                   # the sentence, within its line
        if ex and not x[ex[-1][1]:a].replace('\\n', '').strip():      # consecutive sentences go together
            ex[-1] = [ex[-1][0], max(b, ex[-1][1]), ex[-1][2] + n]
        else:
            ex.append([a, b, n])
    return [(a, b) for a, b, n in ex if n > KT]


def scrub_target(x):
    """(10) the paragraph below the heading 'Exact target' of plan.md, with or without its heading"""
    if 'Exact target' in x:
        def r(m):
            cnt['target_paragraphs_removed'] += 1
            cnt['target_chars_removed'] += len(m.group(2))
            return m.group(1) + TARGET_REPL
        x = TARGET.sub(r, x)
    ex = target_groups(x)
    if not ex:
        return x
    out, last = [], 0
    for a, b in ex:
        out += [x[last:a], TARGET_REPL]
        cnt['target_headless_removed'] += 1
        cnt['target_headless_chars'] += b - a
        last = b
    return ''.join(out) + x[last:]


def env_spans(x, units=('line', 'sentence')):
    return [(a, b) for u in units for k in (2, 3) for a, b, _ in windows(x, k, WE[u, k])]


def scrub_env(x):
    """(11) sentences on the network rules or on what the stop hook asked; due times"""
    sp = env_spans(x, ('line',))
    if sp:
        x = replace_sentences(x, sp, ENV_REPL, 'env_sentences_removed', line_span)
    sp = env_spans(x, ('sentence',))
    if sp:
        x = replace_sentences(x, sp, ENV_REPL, 'env_sentences_removed')
    def r(m):
        cnt['due_json_removed'] += 1
        return m.group(1) + '[due time removed]'
    x = DUEJ.sub(r, x)
    name, rx, rep = PARA[1]
    def r2(m):
        cnt['due_text_removed'] += 1
        return keep_paren(m, rep)
    x = rx.sub(r2, x)
    name, rx, rep = PARA[2]
    def r4(m):
        cnt['cadence_text_removed'] += 1
        return rep
    x = rx.sub(r4, x)
    def r3(m):
        cnt['msdue_removed'] += 1
        return MSDUE_REPL
    return MSDUE.sub(r3, x)


def rule_spans(x):
    return [(a, b) for k in sorted(WR) for a, b, _ in windows(x, k, WR[k])]


def scrub_rule(x):
    """(12) restatements of rules of the instructions"""
    sp = rule_spans(x)
    if not sp:
        return x
    sp.sort()
    ex = []
    for a, b in sp:
        if ex and a <= ex[-1][1]:
            ex[-1] = (ex[-1][0], max(b, ex[-1][1]))
        else:
            ex.append((a, b))
    out, last = [], 0
    for a, b in ex:
        out += [x[last:a], RULE_REPL]
        cnt['rule_phrases_removed'] += 1
        last = b
    return ''.join(out) + x[last:]


def scrub_memread(d):
    """(9) tool results of tool calls that read a file in the memory folder"""
    c = (d.get('message') or {}).get('content') if isinstance(d.get('message'), dict) else None
    if not isinstance(c, list):
        return d
    if d.get('type') == 'assistant':
        for it in c:
            if isinstance(it, dict) and it.get('type') == 'tool_use' and MEMDIR.search(json.dumps(it.get('input'))):
                mem_ids.add(it['id'])
        return d
    hit = False
    for it in c:
        if isinstance(it, dict) and it.get('type') == 'tool_result' and it.get('tool_use_id') in mem_ids:
            it['content'] = MEMO_READ_REPL
            hit = True
            cnt['memory_reads_removed'] += 1
    if hit and 'toolUseResult' in d:
        d['toolUseResult'] = walk(d['toolUseResult'], lambda s: MEMO_READ_REPL if len(s) > 60 else s)
    return d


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
            assert cnt['summary_sec6_removed'] == before + 1, d.get('timestamp')
            cnt['summaries'] += 1
            d = walk(d, scrub_sum_sent)
        d = scrub_memread(d)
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
        if 'name: ' in s:
            d = walk(d, scrub_memo)
        if converted(d):
            d = walk(d, scrub_target)
            d = walk(d, scrub_env)
            d = walk(d, scrub_rule)
        if converted(d):
            before = cnt['w9_runs_removed'] + cnt['quote6_removed']
            d = walk(d, scrub_quotes)
            d = walk(d, scrub_w9)
            if cnt['w9_runs_removed'] + cnt['quote6_removed'] > before:
                w9_records.append({'type': d.get('type'), 'timestamp': d.get('timestamp'),
                                   'runs': cnt['w9_runs_removed'] + cnt['quote6_removed'] - before})
        line = json.dumps(d, ensure_ascii=False)
        out.write(line + '\n')
        if d.get('type') not in KEEP_TYPES:
            cnt['unchecked:' + str(d.get('type'))] += 1
            continue
        assert not has_prompt(line), (d.get('type'), d.get('timestamp'))
        assert CMD_MARK not in line
        for st in strings(d):
            assert not find_all(st, FOCUS), d.get('timestamp')
            assert not find_all(st, RESUME), d.get('timestamp')
            assert not find_all(st, FOCUS_HEAD) and not find_all(st, FOCUS_TAIL), d.get('timestamp')
            if converted(d):
                assert not w9_runs(st), (d.get('type'), d.get('timestamp'))
                assert not env_spans(st) and all(m.group(2) == TARGET_REPL for m in TARGET.finditer(st)), (d.get('type'), d.get('timestamp'))
                assert not target_groups(st), (d.get('type'), d.get('timestamp'))
                assert not rule_spans(st) and not MSDUE.search(st) and not PARA[1][1].search(st) and not PARA[2][1].search(st), \
                    (d.get('type'), d.get('timestamp'))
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
