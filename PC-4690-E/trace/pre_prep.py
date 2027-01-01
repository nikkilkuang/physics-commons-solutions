#!/usr/bin/env python3
r"""Prepare one redacted Claude Code session file of the PC-4690 v3 run (the whole run, to its end) before
runner/pctrace_prep.py.

  python3 -I pre_prep.py <redacted.jsonl.gz> <out.jsonl.gz> <counts.json> --w9 <hashes.json> --rules <hashes.json>
          [--main] [--log <removed.jsonl>]

No text of the runner instructions (the runner prompt and its template, the template of the prompt of the earlier run, the
focus notes of the stop hook, the note from us that the run read in its folder prior/) is kept, verbatim or restated. So
that this file holds none of that wording, every passage is recognised by its place, by a generic pattern, or by the
length and sha256 of a piece of text (or the sha256 of its normalised words), never by the text itself. Adapted from the
pre_prep.py of the first PC-4690 package (steps 1, 3, 4) and of the second PC-6437 package (steps 5-11). In every converted
record the steps 7-9 are applied in the order 7, 8, 9.

1. (--main) The runner prompt: the first user message of the main session is the task prompt of the runner, which is not
   published. It begins with an opening sentence recognised by its length PROMPT_LEN and sha256 PROMPT_SHA256. The user
   record whose content is a string beginning with it is kept with PROMPT_REPL as its text (asserted: exactly one).
2. (no step: the run was not resumed; asserted by the absence of any other user message of the runner.)
3. Compaction summaries (main: N_SUMMARIES, asserted; subagents: as many as the file has). In each, the body of section
   "## 1. Primary Request and Intent" (up to "## 2."; in the main session it restates the runner prompt: the task as
   given, the budget and deadline, the target, the stretch target and the fallback, the milestones with their due times,
   the rules, the deliverables, the Stop-hook message; in a subagent session it restates the brief of the main agent), of
   section "## 6. All user messages" (up to "## 7"; it lists and quotes the user messages) and of section "## 7. Pending
   Tasks" (up to "## 8"; its lists mix the next steps with restatements of the rules and milestones) is replaced by a
   marker. The rest of each summary (the run's own account of its work, its claim and its state) is kept, except for the
   passages of steps 5-11.
4. (--main) The note from us: at the start the agent printed prior/COORDINATOR_NOTE.md, a note from us to the run (in the
   folder prior/ with the earlier run's output, not published). In every string value, the text from the heading of the
   note (NOTE_START) to the end of its last sentence (NOTE_END) is replaced by NOTE_REPL (asserted: one record, among the
   first 40 of the file, and a span of 1,700-1,840 characters each time). Pieces of it elsewhere are removed by step 8 (its windows are in the --w9 lists).
5. The focus note of the stop hook (the runner's own message when the agent tries to stop): every copy of the focus note of
   this run (FOCUS, by first words, length and sha256) and of the earlier run (FOCUS_OLD) is replaced by FOCUS_REPL.
   Afterwards neither the first nor the last 40 characters of a note occur (asserted; both notes begin and end with the
   same words). The generic reminder of the stop hook that follows the note is kept.
6. In every user, assistant, system or attachment record: the arguments of the LaTeX address macros of third-party papers
   (\address, \curraddr, \email, \affil, ..., and \thanks, \footnote, \center if they hold an e-mail address; ends of
   addresses cut off in an output) by ADDR_REPL.
7. Rule sentences: in every string value of the converted records (the referee briefs, their echoes, the files and the
   compaction summaries that copy them), every sentence whose normalised words have their sha256 in the list
   'rule_sentences' of --rules (sentences that restate the runner's rules on publication, network use, environment
   variables and timestamps; made by make_rules.py, internal) is replaced by RULES_REPL, consecutive ones by one marker; every sentence in the list
   'milestone_sentences' by MS_REPL; every line or sentence in the list 'plan_lines' (lines of the run's plan.md and
   status.json that restate the target, the stretch target, the fallback or a rule) by W9_REPL.
8. Remaining words of the runner's instructions: in every string value of the converted records (user, assistant, system,
   and attachments of type queued_command), (a) every double-quoted passage on one line (at most 1500 characters) that
   contains a 6-word window of the instruction files is replaced by W9_REPL inside the quotation marks, (b) every maximal
   run of words covered by 9-word windows of them is replaced by W9_REPL (widened to the enclosing quotation), and (c)
   every maximal run of words covered by 6-word windows of the target sections of the two runner prompts (the target, the
   stretch target, the fallback, the milestones, the claim rules) is replaced by TARGET_REPL. The windows are given as
   sha256 only (--w9, made by make_w9.py, internal). Not in these lists: windows that occur in the public texts (task.md,
   the issue texts of #17213, #148 and #11278 and the materials of #148 and #11278 that the run read), windows of a short
   internal list of mathematical statements, public facts and findings of the run that share words with the instructions,
   and mathematical windows (formulas and ranges); for (a) and (b) also the windows that occur in the run's own texts (its
   solution texts and README; not its referee briefs, plan, log or status file). For (c) the run's own texts are not
   exempt: their restatements of the target are removed as well (counted as w6t_own). Afterwards no such window is left
   in these records (asserted).
9. Due times, deadlines, time remaining and other timing rules (every converted record): (a) generic patterns,
   case-insensitive: a deadline or a due time followed by a clock time, a clock time followed by the word "deadline", the
   label of an intermediate step followed by a clock time, a clock time after the word "refresh", the "due" fields of
   status.json (also as printed by Python), the time remaining as printed by the stop hook or written by the agent (a
   number of hours or minutes with "left" or "remaining") are replaced by short markers;
   (b) phrases and clauses that restate other timing rules or a due time without a clock time, recognised by the sha256
   of their first word, of their first two words and of the whole phrase (list 'timing' of --rules), are replaced by
   TIMING_REPL of their kind (a phrase that holds an opening parenthesis or backquote but not the closing one is widened
   by the closing one if it follows; a clause of the kind log_clause is removed with the punctuation before it; of a phrase
   of the kind due_last only the last word is replaced; a phrase whose last word is "due" is skipped if "to" follows or if
   that word begins a marker);
   (c) passages where the run restates what a milestone of the runner instructions consists of, recognised in the same
   way (list 'milestone' of --rules), are replaced by MS_REPL (kind ms_marker) or deleted (kind ms_drop).
10. (no separate step: the plan lines are handled in step 7.)
11. The runner's process command line (`claude -p ...`) in process listings: every such line is replaced by CMD_REPL.
Afterwards (asserted on every record of type user, assistant, system or attachment): neither the opening sentence of the
runner prompt, nor a piece of a focus note or of the note, nor the command-line mark occurs; in converted records no
window of step 8, no sentence or line of step 7, no phrase of steps 9b and 9c, and no word pair of the list
'milestone_absent' of --rules.
Every other record is copied unchanged (re-serialized as JSON).
"""
import gzip, hashlib, json, re, sys
from collections import Counter

PROMPT_LEN = 73   # the opening sentence of the runner prompts: its length and sha256 (UTF-8)
PROMPT_SHA256 = 'e208916b5324dae28a066c0ec45dee5379f1fe9aa46e273fc40ca67d34ab8b48'
PROMPT_WORDS = 'You are '   # its first two words, where the search for it starts
N_SUMMARIES_MAIN = 24
FOCUS = ('Work on ', 294, '341fe1e00cd46b363762f88fc4b79850b0d9b7d4946fbdf27d1de1faae647423')       # this run's note
FOCUS_OLD = ('Work on ', 305, '68a437274498bc870c62b48e394a2abce951899d1ed257573aa03dd868961302')   # the earlier run's note
FOCUS_HEAD = ('Work on ', 40, 'a5480e75967d922d62e157cb03a324ad6a8aff0d7fd21afbdfe0e1d688f51fb4')  # first 40 characters of both
FOCUS_TAIL = ('uctio', 40, 'b3903977fb9aa2b045b26baa6d3805a907b7403ae5229b6c059d6e71a1f0958c')     # last 40 characters of both
NOTE_START = ('# ', 39, 'c8bf37a6bd861af2fb287e84fb02a8e71283a4da19f348a327b19810c101b49f')      # as in the first PC-4690 package
NOTE_MID = ('What ', 52, '48e8265099b50a6c4b5bfd7fdf8423351429b67349c4bb1be9e7f404cec1b520')
NOTE_END = ('strictly ', 47, 'a3a47fe4f8af309ab6c0b36099351008b395c81402e89a7fda2c990b2c394d34')
CMD_MARK = 'claude -p '
W = re.compile(r'\w+', re.U)

PROMPT_REPL = ('[Runner prompt removed for the publication: the first message of the session is the task prompt of the runner, '
               'which is not published ({n:,} characters). It names the problem and its task.md, the budget, the machine, the '
               'starting point in prior/, the target, the rules and the deliverables.]')
SEC_REPL = {
    'main': {
        'sec1': ('\n\n[The body of this section of the compaction summary is removed for the publication: it restates the runner '
                 'prompt, which is not published (the task as given, the budget, the target, the stretch target and the '
                 'fallback, the milestones, the rules on the claim and on the work, the deliverables, the Stop-hook message and '
                 'verbatim quotations of the rules), together with the problem statement of task.md and instructions of the '
                 'environment ({n:,} characters removed).]\n\n'),
        'sec6': ('\n\n[The body of this section of the compaction summary is removed for the publication: it lists and quotes '
                 'the user messages of the session, that is, the runner prompt and the Stop-hook messages of the runner, which '
                 'are not published ({n:,} characters removed).]\n\n'),
        'sec7': ('\n\n[The body of this section of the compaction summary is removed for the publication: its lists of next '
                 'steps restate rules and milestones of the runner prompt, which is not published ({n:,} characters '
                 'removed).]\n\n')},
    'sub': {
        'sec1': ('\n\n[The body of this section of the compaction summary is removed for the publication: it restates the brief '
                 'of the main agent (the first message of this record) ({n:,} characters removed).]\n\n'),
        'sec6': ('\n\n[The body of this section of the compaction summary is removed for the publication: it lists and quotes '
                 'the user messages of the session, that is, the brief of the main agent (the first message of this record) '
                 '({n:,} characters removed).]\n\n'),
        'sec7': ('\n\n[The body of this section of the compaction summary is removed for the publication: its list of pending '
                 'tasks restates the brief of the main agent ({n:,} characters removed).]\n\n')}}
SECS = (('## 1. Primary Request and Intent', '\n## 2.', 'sec1'), ('## 6. All user messages', '\n## 7', 'sec6'),
        ('## 7. Pending Tasks', '\n## 8', 'sec7'))
NOTE_REPL = ('[Removed for the publication: the text of prior/COORDINATOR_NOTE.md ({n:,} characters), a short note from us '
             'to the run that summarises an independent review of the earlier run\'s output; see "How this was produced" in '
             'the README of the materials.]')
ADDR_MACROS = ('address', 'curraddr', 'email', 'addressemail', 'urladdr', 'ead', 'affil', 'affiliation', 'affiliations',
               'institute')
COND_MACROS = ('thanks', 'footnote', 'center')   # removed only if they hold an e-mail address
MAC = re.compile(r'\\(' + '|'.join(ADDR_MACROS + COND_MACROS) + r')\b\s*(\[[^\]\n]{0,80}\])?\s*\{')
ORPH = re.compile(r'\}[ \t]*\n[ \t]*\\(address|addressemail|email|curraddr|urladdr|maketitle|markboth|author|thanks|date)\b')
ADDR_WORDS = re.compile(r'<email>|\d{4,6}|Universit|Department|Institut|\bUSA\b|@')
ADDR_REPL = '[author address removed]'
FOCUS_REPL = '[focus note of the stop hook removed: it is part of the runner instructions, which are not published]'
W9_REPL = '[words of the runner instructions removed]'
TARGET_REPL = '[restatement of the target of the runner instructions removed]'
RULES_REPL = '[restatement of rules of the runner instructions removed]'
MS_REPL = '[milestone description removed]'
CMD_REPL = '[command line of the runner process removed: it holds the runner\'s message and options]'
LINE = re.compile(r'^(\s*\d+\s+)?(.*?)' + re.escape(CMD_MARK) + r'[^\n]*', re.M)

# (9a) generic patterns (case-insensitive)
TIME = r'(?:\d{4}-\d\d-\d\d[ T])?\d\d?:\d\d(?::\d\d)?Z?(?: ?\(?UTC\)?)?'
TIME_NP = r'(?:\d{4}-\d\d-\d\d[ T])?\d\d?:\d\d(?::\d\d)?Z?(?: UTC)?'   # the same without brackets
QTY = r'(?:about |almost |approximately |roughly |only |just |still |under |over |less than |more than |~ ?)?'
DUR = r'\d+(?:[.,]\d+)?\s?(?:h|hrs?|hours?|min|mins|minutes?)\b(?:\s?\d+\s?(?:min|mins|minutes?)\b)?'
DUE = [('deadline', re.compile(r'(?i)\b(?:final )?deadline(?: is|:)?\s*(?:\*\*)?(?:(?:about|~) ?)?' + TIME + r'(?:\*\*)?'),
        '[deadline removed]'),
       ('milestone_time', re.compile(r'(?i)\b(M[12])(\*\*)?[ ,]*\(?(?:is )?(?:due:? ?)?(?:by |at )?(?:about |~ ?)?' + TIME + r'\)?'),
        r'\1\2 [due time removed]'),
       ('milestone_by', re.compile(r'(?i)\b(M[12]\b[^\n()]{0,20}?)\b(?:by|before) (?:about |~ ?)?' + TIME_NP),
        r'\1[due time removed]'),
       ('due', re.compile(r'(?i)\(?\b(?:is )?due:? (?:by |at )?(?:about |~ ?)?' + TIME + r'\)?'), '[due time removed]'),
       ('refresh', re.compile(r'(?i)\b(refresh) (?:(?:by|at|around) )?(?:about |~ ?)?' + TIME_NP), r'\1 [due time removed]'),
       ('due_field', re.compile(r'''(?i)(["']due["']: ?)["']\d{4}-\d\d-\d\d(?:T\d\d:\d\d(?::\d\d)?Z?)?["']'''),
        r'\1"[due time removed]"'),
       ('time_remaining', re.compile(r'(?i)\b(?:time remaining|time left|remaining time|time budget left)\b:?\s?(?:is )?' + QTY + DUR),
        '[time remaining removed]'),
       ('time_left', re.compile(r'(?i)(?<![\w.])' + QTY + DUR + r'\s(?:of (?:wall[- ]clock |the budget )?)?(?:left|remaining|remain|to go)\b'),
        '[time remaining removed]'),
       ('time_deadline', re.compile(r'(?i)\b(the )?' + TIME_NP + r' deadline\b'), r'\1[deadline removed]')]
TIMING_REPL = {'timing': '[timing rule removed]', 'due_time': '[due time removed]',
               'rule': '[rule of the runner instructions removed]',
               'clause': '[rule of the runner instructions removed]', 'log_clause': '', 'due_last': '[due time removed]',
               'time_left': '[time remaining removed]', 'deadline': '[deadline removed]', 'ms_marker': MS_REPL, 'ms_drop': ''}
SUFFIX = re.compile(r' (?:at|since) (?:about |~ ?)?' + TIME_NP)   # a clock time after a phrase of kind due_time


def _sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def is_start(s):
    return _sha(s[:PROMPT_LEN]) == PROMPT_SHA256


def has_prompt(s):
    i = s.find(PROMPT_WORDS)
    while i >= 0:
        if is_start(s[i:]):
            return True
        i = s.find(PROMPT_WORDS, i + 1)
    return False


def find_all(s, piece, start=0):
    """start positions of the piece (first words, length, sha256) in s"""
    w, n, h = piece
    out, i = [], s.find(w, start)
    while i >= 0:
        if _sha(s[i:i + n]) == h:
            out.append(i)
        i = s.find(w, i + 1)
    return out


def has_focus_piece(s):
    return bool(find_all(s, FOCUS_HEAD) or find_all(s, FOCUS_TAIL))


def has_note_piece(s):
    return bool(find_all(s, NOTE_START) or find_all(s, NOTE_MID) or find_all(s, NOTE_END))


def strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, list):
        for v in x:
            yield from strings(v)
    elif isinstance(x, dict):
        for v in x.values():
            yield from strings(v)


def walk(x, f):
    if isinstance(x, str):
        return f(x)
    if isinstance(x, list):
        return [walk(v, f) for v in x]
    if isinstance(x, dict):
        return {k: walk(v, f) for k, v in x.items()}
    return x


a = sys.argv
src, dst, cnt_path = a[1:4]
main = '--main' in a
WIN = json.load(open(a[a.index('--w9') + 1]))
W9, W6 = set(WIN['sha256']), set(WIN['sha256_w6'])
W6T = set(WIN['sha256_w6t'])
W6T_OWN = set(WIN['sha256_w6t_own'])
RULES = json.load(open(a[a.index('--rules') + 1]))
RULE_H = set(RULES['rule_sentences'])
TIM_ALL = RULES['timing'] + RULES['milestone']
TIM = {e['sha']: (e['n'], e['kind']) for e in TIM_ALL}
TIM1 = {e['sha'] for e in TIM_ALL if e['n'] == 1}
TFIRST = {e['first'] for e in TIM_ALL if e['n'] > 1}
TFIRST2 = {e['first2'] for e in TIM_ALL if e['n'] > 1}
TLENS = sorted({e['n'] for e in TIM_ALL if e['n'] > 1}, reverse=True)
ABS_FIRST = {e['first'] for e in RULES['milestone_absent']}
ABS = {e['sha'] for e in RULES['milestone_absent']}
SENT_H = {**{h: (W9_REPL, 'plan') for h in RULES['plan_lines']}, **{h: (RULES_REPL, 'rule') for h in RULE_H},
          **{h: (MS_REPL, 'milestone') for h in RULES['milestone_sentences']}}
MEMO = {}
cnt = Counter()
LOG = open(a[a.index('--log') + 1], 'w', encoding='utf-8') if '--log' in a else None   # internal check: the removed texts
CUR = ['']


def log(kind, old):
    if LOG:
        LOG.write(json.dumps({'t': CUR[0], 'kind': kind, 'old': old}, ensure_ascii=False) + '\n')


note_records, focus_user = [], []


def scrub_summary(x, who):
    if SECS[0][0] in x and SECS[1][0] in x:
        for sec, nxt, key in SECS:
            assert x.count(sec) == 1, sec
            i = x.index(sec) + len(sec)
            j = x.index(nxt, i)
            cnt[key + '_removed'] += 1
            cnt[key + '_chars_removed'] += j - i
            x = x[:i] + SEC_REPL[who][key].format(n=j - i) + x[j:].lstrip('\n')
        assert not has_prompt(x)
    return x


def scrub_note(x):
    """each span from NOTE_START to the first NOTE_END after it"""
    parts, k = [], 0
    while True:
        s = find_all(x, NOTE_START, k)
        if not s:
            break
        i = s[0]
        e = find_all(x, NOTE_END, i + NOTE_START[1])
        if not e:
            break
        n = e[0] + NOTE_END[1] - i
        assert 1700 <= n <= 1840, n
        cnt['note_copies_removed'] += 1
        cnt['note_chars_removed'] += n
        parts += [x[k:i], NOTE_REPL.format(n=n)]
        k = i + n
    return ''.join(parts) + x[k:]


def group_end(s, j):
    depth, k, lim = 1, j, min(len(s), j + 2000)
    while k < lim:
        ch = s[k]
        if ch == '\\':
            k += 2
            continue
        if ch == '{':
            depth += 1
        elif ch == '}':
            depth -= 1
            if depth == 0:
                return k, True
        k += 1
    e = s.find('\n\n', j)
    return (e if 0 <= e < lim else lim), False


def orphan_start(s, k):
    depth, i = 1, k - 1
    while i >= 0 and k - i <= 800:
        ch = s[i]
        if ch == '}' and (i == 0 or s[i - 1] != '\\'):
            depth += 1
        elif ch == '{' and (i == 0 or s[i - 1] != '\\'):
            depth -= 1
            if depth == 0:
                return None
        if ch == '\n' and (s[i + 1:i + 2] == '\n' or re.match(r'\d+[:-]', s[i + 1:i + 8]) or
                           (i > 0 and s[i - 1] == '\n')):
            j = s.index('\n', i + 1) + 1 if re.match(r'\d+[:-]', s[i + 1:i + 8]) else i + 1
            return j if j < k else None
        i -= 1
    return 0 if i < 0 else None


def scrub_addr(s):
    if '\\' not in s:
        return s
    out, pos = [], 0
    for m in MAC.finditer(s):
        if m.start() < pos:
            continue
        j = m.end()
        e, closed = group_end(s, j)
        body = s[j:e]
        if m.group(1) in COND_MACROS and not re.search(r'<email>|[Ee]-?mail|\\email', body):
            continue
        out += [s[pos:j], ADDR_REPL]
        cnt['addr:' + m.group(1)] += 1
        cnt['addr_chars_removed'] += len(body)
        cnt['addr_unclosed'] += not closed
        pos = e
    s = ''.join(out) + s[pos:]
    for m in reversed(list(ORPH.finditer(s))):
        b = orphan_start(s, m.start())
        if b is not None and ADDR_WORDS.search(s[b:m.start()]) and ADDR_REPL not in s[b:m.start()]:
            cnt['addr:orphan'] += 1
            cnt['addr_chars_removed'] += m.start() - b
            s = s[:b] + ADDR_REPL + s[m.start():]
    return s


def scrub_focus(x):
    sp = sorted([(i, i + FOCUS[1], 'this_run') for i in find_all(x, FOCUS)] +
                [(i, i + FOCUS_OLD[1], 'earlier_run') for i in find_all(x, FOCUS_OLD)])
    if not sp:
        return x
    out, last = [], 0
    for i, j, kind in sp:
        out += [x[last:i], FOCUS_REPL]
        cnt['focus_chars_removed'] += j - i
        cnt['focus_notes_' + kind] += 1
        last = j
    cnt['focus_notes_removed'] += len(sp)
    return ''.join(out) + x[last:]


def scrub_cmd(x):
    if CMD_MARK in x:
        def rep(m):
            cnt['cmdline_chars_removed'] += len(m.group(0)) - len(m.group(1) or '')
            return (m.group(1) or '') + CMD_REPL
        y, k = LINE.subn(rep, x)
        cnt['cmdline_lines_removed'] += k
        return y
    return x


def norm(s):
    return ' '.join(W.findall(s.lower()))


MIN_SENT = 12   # lines and sentences of at most this many characters are not looked up


def sentences(line):
    out, i = [], 0
    for m in re.finditer(r'(?<=[.;!?])\s+(?=[A-Z(`*"\-])', line):
        out.append(line[i:m.start()])
        i = m.end()
    out.append(line[i:])
    return out


def scrub_sent(x, H):
    """every sentence (or whole line) whose normalised words have their sha256 in H (sha256 -> (marker, key)) -> its marker;
    consecutive ones with the same marker -> one marker"""
    if len(x) <= MIN_SENT:
        return x
    hits = []
    for ln in x.split('\n'):
        hl = _sha(norm(ln)) if len(ln.strip()) > MIN_SENT else None
        hits.append((hl if hl in H else None, [] if hl in H else
                     [(st, (_sha(norm(st)) if len(st.strip()) > MIN_SENT else None)) for st in sentences(ln)]))
    if not any(h or any(hs in H for _, hs in sts) for h, sts in hits):
        return x
    L, prev_line = [], None
    for ln, (hl, sts) in zip(x.split('\n'), hits):
        if hl:
            repl, key = H[hl]
            cnt[key + '_lines_removed'] += 1
            log(key, ln)
            cnt[key + '_chars_removed'] += len(ln)
            if prev_line != repl:
                L.append(repl)
            prev_line = repl
            continue
        prev_line = None
        keep, prev = [], None
        for st, hs in sts:
            if hs in H:
                repl, key = H[hs]
                cnt[key + '_sentences_removed'] += 1
                log(key, st)
                cnt[key + '_chars_removed'] += len(st)
                if prev != repl:
                    keep.append(repl)
                prev = repl
            else:
                keep.append(st)
                prev = None
        L.append(' '.join(keep))
    return '\n'.join(L)


def has_sent(x):
    for ln in x.split('\n'):
        if len(ln.strip()) > MIN_SENT and _sha(norm(ln)) in SENT_H:
            return True
        if any(len(st.strip()) > MIN_SENT and _sha(norm(st)) in SENT_H for st in sentences(ln)):
            return True
    return False


def windows(x, k, H):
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
    return windows(x, 9, W9) if len(x) >= 30 else []


def w6t_runs(x):
    return windows(x, 6, W6T) if len(x) >= 20 else []


QOPEN, QCLOSE = '"\u201c', '"\u201d'
QUOTE = re.compile(r'(?<!")["\u201c]([^"\u201c\u201d\n]{20,1500})["\u201d](?!")')


def quoted(x, a, b):
    i = max(x.rfind(q, 0, a) for q in QOPEN)
    j = min([k for k in (x.find(q, b) for q in QCLOSE) if k >= 0] or [-1])
    if i < 0 or j < 0 or j - i > 1500 or '\n' in x[i:a] or '\n' in x[b:j]:
        return a, b
    if any(q in x[i + 1:a] + x[b:j] for q in QOPEN + QCLOSE):
        return a, b
    return i + 1, j


def scrub_quotes(x):
    if len(x) < 30 or ('"' not in x and '\u201c' not in x):
        return x
    out, last, k = [], 0, 0
    for m in QUOTE.finditer(x):
        if windows(m.group(1), 6, W6):
            out += [x[last:m.start(1)], W9_REPL]
            last = m.end(1)
            k += 1
            cnt['quote6_words_removed'] += len(W.findall(m.group(1)))
            log('quote6', m.group(1))
    if not k:
        return x
    cnt['quote6_removed'] += k
    return ''.join(out) + x[last:]


def scrub_runs(x, finder, repl, key, widen):
    sp = finder(x)
    if not sp:
        return x
    ex = []
    for a, b, k in sp:
        a2, b2 = quoted(x, a, b) if widen else (a, b)
        cnt[key + '_quotes_widened'] += (a2, b2) != (a, b)
        if ex and a2 <= ex[-1][1]:
            ex[-1] = (ex[-1][0], max(b2, ex[-1][1]), ex[-1][2] + k)
        else:
            ex.append((a2, b2, k))
    out, last = [], 0
    for a, b, k in ex:
        out += [x[last:a], repl]
        cnt[key + '_runs_removed'] += 1
        log(key, x[a:b])
        log(key + '_ctx', x[max(0, a - 120):b + 60])
        cnt[key + '_words_removed'] += k
        cnt[key + '_chars_removed'] += b - a
        last = b
    return ''.join(out) + x[last:]


def scrub_w9(x):
    return scrub_runs(x, w9_runs, W9_REPL, 'w9', True)


def scrub_w6t(x):
    if len(x) >= 20:   # counts: runs of target windows that also occur in the run's own texts
        cnt['w6t_own_runs'] += len(windows(x, 6, W6T_OWN))
    return scrub_runs(x, w6t_runs, TARGET_REPL, 'w6t', False)


def scrub_due(x):
    if len(x) < 8:
        return x
    for name, rx, rep in DUE:
        for m in rx.finditer(x):
            log('due:' + name, x[max(0, m.start() - 60):m.end() + 20])
        x, k = rx.subn(rep, x)
        cnt['due:' + name] += k
    return x


def scrub_plan_rules(x):
    return scrub_sent(x, SENT_H)


def first_ok(t):
    v = MEMO.get(t)
    if v is None:
        h = _sha(t)
        v = MEMO[t] = (h in TIM1, h in TFIRST, h in ABS_FIRST)
    return v


def timing_spans(x):
    """(start, end, kind) of the phrases of step 9b in x"""
    ws = list(W.finditer(x))
    low = [m.group(0).lower() for m in ws]
    out, i = [], 0
    while i < len(low):
        one, first, _ = first_ok(low[i])
        hit = None
        if first and i + 1 < len(low) and _sha(low[i] + ' ' + low[i + 1]) in TFIRST2:
            for n in TLENS:
                e = TIM.get(_sha(' '.join(low[i:i + n]))) if i + n <= len(low) else None
                if e and e[0] == n:
                    hit = (n, e[1])
                    break
        if hit is None and one:
            hit = (1, TIM[_sha(low[i])][1])
        if hit is None:
            i += 1
            continue
        n, kind = hit
        if low[i + n - 1] == 'due' and ((i + n < len(low) and low[i + n] == 'to') or
                                         x[ws[i + n - 1].start() - 1:ws[i + n - 1].start()] == '['):
            i += 1
            continue
        a, b = ws[i].start(), ws[i + n - 1].end()

        def gap(p):
            return x[ws[p].end():ws[p + 1].start()] == ' '
        if kind == 'timing':
            j = i
            if j >= 2 and low[j - 2] == 'at' and low[j - 1] == 'least' and gap(j - 2) and gap(j - 1):
                j -= 2
            if j >= 1 and low[j - 1] in ('and', 'then') and gap(j - 1):
                j -= 1
            a = ws[j].start()
        elif kind == 'due_time':
            if i >= 1 and low[i - 1] == 'is' and gap(i - 1):
                a = ws[i - 1].start()
            m = SUFFIX.match(x, b)
            if m:
                b = m.end()
        elif kind == 'log_clause':
            k = a
            while k > 0 and x[k - 1] == ' ':
                k -= 1
            if k > 0 and x[k - 1] in ';,':
                a = k - 1
        elif kind == 'clause' and x[b:b + 1] == '.':
            b += 1
        elif kind == 'due_last':
            a = ws[i + n - 1].start()
        elif kind == 'ms_drop':
            if a > 0 and x[a - 1] == '(' and x[b:b + 1] == ')':
                a, b = a - 1, b + 1
                if a > 0 and x[a - 1] == ' ':
                    a -= 1
            elif x[b:b + 1] == ' ':
                b += 1
        if x[a:b].count('(') > x[a:b].count(')') and x[b:b + 1] == ')':
            b += 1
        if x[a:b].count('`') % 2 and x[b:b + 1] == '`':
            b += 1
        out.append((a, b, kind))
        i += n
    return out


def scrub_timing(x):
    if len(x) < 5:
        return x
    sp = timing_spans(x)
    if not sp:
        return x
    out, last = [], 0
    for a, b, kind in sp:
        out += [x[last:a], TIMING_REPL[kind]]
        key = ('milestone:' if kind.startswith('ms_') else 'timing:') + kind
        cnt[key] += 1
        log(key, x[max(0, a - 60):b + 20])
        last = b
    return ''.join(out) + x[last:]


def has_absent(x):
    low = [m.group(0).lower() for m in W.finditer(x)]
    return any(first_ok(low[i])[2] and _sha(low[i] + ' ' + low[i + 1]) in ABS for i in range(len(low) - 1))


KEEP_TYPES = ('user', 'assistant', 'system', 'attachment')


def converted(d):
    return d.get('type') in ('user', 'assistant', 'system') or \
        (d.get('type') == 'attachment' and (d.get('attachment') or {}).get('type') == 'queued_command')


def rtype(d):
    return str(d.get('type')) + (':' + d['subtype'] if d.get('subtype') else '') + \
        (':' + str(d['attachment'].get('type', '')) if d.get('type') == 'attachment' else '') + \
        (':compaction_summary' if d.get('isCompactSummary') else '')


user_texts = []
with gzip.open(src, 'rt', encoding='utf-8') as f, gzip.open(dst, 'wt', encoding='utf-8') as out:
    for line in f:
        d = json.loads(line)
        cnt['records'] += 1
        CUR[0] = f'{cnt["records"] - 1} {d.get("timestamp")} {rtype(d) if isinstance(d.get("type"), str) else ""}'
        msg = d.get('message') if isinstance(d.get('message'), dict) else {}
        c = msg.get('content')
        if isinstance(c, list) and len(c) == 1 and isinstance(c[0], dict) and c[0].get('type') == 'text':
            c = c[0].get('text')
        if d.get('type') == 'user' and isinstance(c, str) and not d.get('isCompactSummary') and not d.get('isMeta'):
            user_texts.append(d.get('timestamp'))
        if main and d.get('type') == 'user' and isinstance(c, str) and is_start(c):
            if isinstance(msg['content'], str):
                msg['content'] = PROMPT_REPL.format(n=len(c))
            else:
                msg['content'][0]['text'] = PROMPT_REPL.format(n=len(c))
            cnt['runner_prompt_replaced'] += 1
            cnt['runner_prompt_chars'] += len(c)
        if d.get('type') == 'user' and d.get('isCompactSummary'):
            before = cnt['sec1_removed']
            d = walk(d, lambda x: scrub_summary(x, 'main' if main else 'sub'))
            assert cnt['sec1_removed'] == before + 1 and cnt['sec6_removed'] == before + 1 and \
                cnt['sec7_removed'] == before + 1, d.get('timestamp')
            cnt['summaries'] += 1
        s = json.dumps(d, ensure_ascii=False)
        if main and d.get('type') in ('user', 'assistant', 'system') and find_all(s, NOTE_START):
            before = cnt['note_copies_removed']
            d = walk(d, scrub_note)
            if cnt['note_copies_removed'] > before:
                note_records.append({'record': cnt['records'] - 1, 'type': d.get('type'), 'timestamp': d.get('timestamp'),
                                     'copies': cnt['note_copies_removed'] - before})
        if d.get('type') in KEEP_TYPES and '\\\\' in s:
            before = cnt['addr_chars_removed']
            d = walk(d, scrub_addr)
            if cnt['addr_chars_removed'] > before:
                cnt['addr_records:' + str(d.get('type'))] += 1
        if FOCUS[0] in s:
            before = cnt['focus_notes_removed']
            d = walk(d, scrub_focus)
            if cnt['focus_notes_removed'] > before:
                cnt['focus_records:' + rtype(d)] += 1
                if d.get('type') == 'user' and not d.get('isCompactSummary'):
                    focus_user.append(d.get('timestamp'))
        if CMD_MARK in s:
            d = walk(d, scrub_cmd)
        if converted(d):
            d = walk(d, scrub_plan_rules)
            d = walk(d, scrub_quotes)
            d = walk(d, scrub_w9)
            d = walk(d, scrub_w6t)
            d = walk(d, scrub_due)
            d = walk(d, scrub_timing)
        line = json.dumps(d, ensure_ascii=False)
        out.write(line + '\n')
        if d.get('type') not in KEEP_TYPES:
            cnt['unchecked:' + str(d.get('type'))] += 1
            continue
        assert not has_prompt(line), (d.get('type'), d.get('timestamp'))
        assert CMD_MARK not in line, d.get('timestamp')
        for st in strings(d):
            assert not (has_prompt(st) or has_focus_piece(st) or has_note_piece(st)), (d.get('type'), d.get('timestamp'))
            if converted(d):
                assert not w9_runs(st), (d.get('type'), d.get('timestamp'))
                assert not w6t_runs(st), (d.get('type'), d.get('timestamp'))
                assert not has_sent(st), d.get('timestamp')
                assert not timing_spans(st), d.get('timestamp')
                assert not has_absent(st), d.get('timestamp')
if main:
    assert cnt['runner_prompt_replaced'] == 1, dict(cnt)
    assert len(user_texts) == 1, user_texts   # the prompt is the only user message of the runner (no resume)
    assert cnt['summaries'] == N_SUMMARIES_MAIN and cnt['sec1_removed'] == N_SUMMARIES_MAIN, dict(cnt)
    assert len(note_records) == 1 and note_records[0]['record'] < 40, note_records   # printed at the start of the run
res = dict(cnt)
res['note_records'] = note_records
res['focus_user_records'] = len(focus_user)
json.dump(res, open(cnt_path, 'w'), indent=1)
print(json.dumps(res))
