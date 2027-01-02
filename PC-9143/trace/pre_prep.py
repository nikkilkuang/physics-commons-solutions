#!/usr/bin/env python3
r"""Prepare one redacted Claude Code session file of the PC-9143 run (one run, no resume, no cut) before
runner/pctrace_prep.py.

  python3 -I pre_prep.py <redacted.jsonl.gz> <out.jsonl.gz> <counts.json> --w9 <hashes.json> --rules <hashes.json> [--main]
          [--log <removed.jsonl>]

No text of the runner instructions (the runner prompt, its template, the focus text of the Stop hook, the fixed sentences
of the hook) and no line of the run's memory notes that restates them is written in this file: every passage is recognised
by its place, by a generic pattern, or by the length and sha256 of a piece of text (or the sha256 of its normalised words),
never by the text itself. The sha256 lists are given with --w9 and --rules (made by make_w9.py and make_rules.py from files
of our working folder that are not included). Adapted from the pre_prep.py of the PC-6437 package (steps 1, 3, 4, 7-11)
and of the PC-2878 package (steps 2 and 5).

1. (--main) Drop the runner prompt: the first user message of the main session, recognised by the length PROMPT_LEN and the
   sha256 PROMPT_SHA256 of its opening sentence (asserted: exactly one).
2. (--main) The Stop hook. When the agent ended its turn, the hook answered "Stop hook feedback:" with the time remaining
   and one of two fixed texts (a reminder of the task, or a request to finish if no file had changed; 'hook' of --rules:
   first words, length, sha256). In each such user message everything after "Stop hook feedback:" is replaced by HOOK_REPL
   (asserted: N_HOOK messages). In every other string value of every record each copy of either text, with the time
   remaining before it, is replaced by HOOK_COPY_REPL.
3. (--main) Compaction summaries (asserted: N_SUMMARIES). In each, the bodies of section "## 1. Primary Request and
   Intent" (it restates the runner prompt: the task as given, the budget and deadline, the target, the suggested route, the
   stretch goal and the fallback, the milestones with their due times, the rules, the deliverables, the Stop-hook message,
   together with the public problem statement), "## 6. All user messages" (it lists and quotes the runner prompt and the
   Stop-hook messages), "## 7. Pending Tasks" (its lists mix the next steps with restatements of the rules, milestones and
   due times) and "## 9. Optional Next Step" (it quotes the latest user messages; up to the fixed closing text of Claude
   Code's summaries, its last occurrence) are replaced by markers. The rest (the run's own account of its work, its claim
   and its state) is kept, except for the passages of the later steps.
4. (--main) Tool outputs that print the run's own session file (SELF_IDS): every string value of these tool results
   (message content and the echo toolUseResult) is replaced by SELF_REPL (asserted: 4 records).
5. The runner's process command line in process listings (`claude -p` followed by the runner prompt): every line that
   contains CMD_MARK is replaced by CMD_REPL, keeping a leading process id and the columns before the command.
6. The run's memory notes (written and printed by the main agent; the subagents were shown the two lines of the memory
   index by Claude Code, in records that are dropped before conversion): the lines of the note on the rules of the run, the
   clauses of the other notes that restate rules of the runner instructions, and the two lines of the index, recognised by
   length and sha256 ('memo' of --rules), are replaced by MEMO_REPL, MEMO_CLAUSE_REPL and MEMO_INDEX_REPL.
7. Rule clauses (converted records: user, assistant, system, attachments of type queued_command): every clause (the text
   between two of: a sentence or clause mark followed by white space, a line break, a tab) whose normalised words have
   their sha256 in 'rule_clauses' of --rules (the clauses of the referee briefs that state the rules on network use and
   publication, and their copies) is replaced by RULES_REPL, consecutive ones by one marker.
8. Milestone descriptions (converted records): the "evidence" texts of the milestones in status.json (as written and as
   printed; a quoted string after the key evidence within MS_CTX characters after M1, M2 or "milestones"), which say what
   each milestone consisted of, are replaced by MS_REPL; passages of 'milestone' of --rules likewise.
9. Due times, the time remaining and other timing rules (converted records): (a) generic patterns, case-insensitive: a
   deadline or a due time followed by a clock time, a milestone label followed by "due" and a clock time, the "due"
   fields of status.json (also as printed by Python), and the time remaining ("... h ... min left", "Time remaining ...")
   are replaced by short markers; other amounts of time left ("... min left", "... minutes are left") and the end of a
   referee's time budget ("budget ends about <clock time>", "budget until about <clock time>", "until roughly <clock
   time>", "stop by <clock time>", "most of the N minutes is still available") and of a time box of the agent ("time box
   until <clock time>", "decision by <clock time>", "files finished by <clock time>") by TIME_NOTE_REPL; (b) phrases of 'timing' of --rules, recognised by the sha256 of their first word, of
   their first two words and of the whole phrase (the words of a phrase of at most three words separated by white space
   or a hyphen only), are replaced by TIMING_REPL of their kind (as in the PC-6437 package).
10. Lines and sentences of the run's plan.md that restate the runner's stretch goal ('plan' of --rules: sha256 of the
   normalised line or sentence, and phrases of kind 'plan' in 'milestone' of --rules, recognised as in step 9b) are
   replaced by W9_REPL, consecutive ones by one marker.
11. Remaining words of the runner instructions (converted records): (a) every double-quoted passage on one line (at most
   1500 characters) at least half of whose words lie in 6-word windows of the instruction files is replaced by W9_REPL
   inside the quotation marks, and (b) every maximal run of words covered by 9-word windows of them is replaced by W9_REPL (widened to the
   enclosing quotation). Words are the [^\W_]+ runs of the lowercased text. Windows that occur in the public task.md (with
   the problem line and the bibliographic lines of the cited papers) or in the run's solution.md are not in the lists.
12. The arguments of the LaTeX address macros of third-party papers (\address, \curraddr, \email, \affil, ..., and
   \thanks, \footnote, \center if they hold an e-mail address; ends of addresses cut off in an output) by ADDR_REPL, in every
   user, assistant, system or attachment record (as in the PC-6437 package).
Afterwards (asserted on every record of type user, assistant, system or attachment): neither the opening sentence of the
runner prompt, nor a Stop-hook text, nor a memory piece (whole, or its first 30 characters), nor the command-line mark
occurs; in converted records no 9-word window of step 11, no clause of step 7, no phrase of step 9b, no line or sentence of
step 10 and no milestone evidence text of step 8. Every other record is copied unchanged (re-serialized as JSON).
"""
import gzip, hashlib, json, re, sys
from collections import Counter

PROMPT_LEN = 73   # the opening sentence of the runner prompt: its length and sha256 (UTF-8)
PROMPT_SHA256 = 'e208916b5324dae28a066c0ec45dee5379f1fe9aa46e273fc40ca67d34ab8b48'
PROMPT_WORDS = 'You are '   # its first two words, where the search for it starts
CMD_MARK = 'claude -p ' + PROMPT_WORDS.strip()   # some listings cut the command line right after these words
SELF_IDS = {'toolu_bdrk_018QLeFtRf9nJ2UsQDyenwSk', 'toolu_bdrk_01XsWzeq1aKp5Lu56iRKx4rg',
            'toolu_bdrk_01GdvzfHymbcacHNGMBdMVcq', 'toolu_bdrk_0129PSmpfu8WTm8Jesz8QS3N'}
N_SUMMARIES = 39
N_HOOK = 20
HOOK_HEAD = 'Stop hook feedback:\n'
HOOK_TIME = re.compile(r'Time remaining: \d+ h \d+ min\. ')
W = re.compile(r'[^\W_]+', re.U)

SEC1 = '## 1. Primary Request and Intent'
SEC1_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: it restates the runner '
             'prompt, which is not published (the task as given, the budget and the deadline, the target, the suggested '
             'route, the stretch goal and the fallback, the milestones with their due times, the rules on the claim and on '
             'the work, the deliverables, the Stop-hook message and verbatim quotations of the rules), together with the '
             'problem statement of task.md ({n:,} characters removed).]\n\n')
SEC6 = '## 6. All user messages'
SEC6_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: it lists and quotes '
             'the user messages of the session, that is, the runner prompt and the Stop-hook messages, which are not '
             'published ({n:,} characters removed).]\n\n')
SEC7 = '## 7. Pending Tasks'
SEC7_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: its lists of next '
             'steps restate rules, milestones and due times of the runner prompt, which is not published ({n:,} characters '
             'removed).]\n\n')
SEC9 = '## 9. Optional Next Step'
SEC9_END = '\nIf you need specific details from before compaction'   # the fixed closing text of Claude Code's summaries
SEC9_REPL = ('\n\n[The body of this section of the compaction summary (the next step) is removed for the publication: it '
             'quotes the runner prompt or the Stop-hook messages ({n:,} characters removed).]\n')
SELF_REPL = ('[Output removed for the publication: it prints parts of the run\'s own session file, which contain the runner '
             'prompt ({n:,} characters).]')
HOOK_REPL = ('[The rest of this message of the runner\'s Stop hook is removed for the publication: the time remaining and a '
             'fixed text of the runner ({kind}; {n:,} characters).]')
HOOK_KIND = {'focus': 'a reminder of the task', 'idle': 'a request to finish, as no file had changed'}
HOOK_COPY_REPL = '[Stop-hook text removed ({n:,} characters)]'
CMD_REPL = '[command line of the runner process removed: it holds the runner prompt and the runner options]'
LINE = re.compile(r'^(\s*\d+\s+)?(.*?)' + re.escape(CMD_MARK) + r'[^\n]*', re.M)
MEMO_REPL = {'line': '[line of the run\'s memory note removed: it restates rules of the runner instructions]',
             'clause': '[rule of the runner instructions removed]',
             'index': '[line of the index of the run\'s memory notes removed]'}
RULES_REPL = '[rules of the run on publication and network use removed]'
MS_REPL = '[milestone description removed]'
W9_REPL = '[words of the runner instructions removed]'
ADDR_MACROS = ('address', 'curraddr', 'email', 'addressemail', 'urladdr', 'ead', 'affil', 'affiliation', 'affiliations',
               'institute')
COND_MACROS = ('thanks', 'footnote', 'center')   # removed only if they hold an e-mail address
MAC = re.compile(r'\\(' + '|'.join(ADDR_MACROS + COND_MACROS) + r')\b\s*(\[[^\]\n]{0,80}\])?\s*\{')
ORPH = re.compile(r'\}[ \t]*\n[ \t]*\\(address|addressemail|email|curraddr|urladdr|maketitle|markboth|author|thanks|date)\b')
ADDR_WORDS = re.compile(r'<email>|\d{4,6}|Universit|Department|Institut|\bUSA\b|@')
ADDR_REPL = '[author address removed]'

# (8) milestone evidence texts
MS_CTX = 400
MS_NEAR = re.compile(r'\bM[12]\b|milestones')
EVID = re.compile(r'''(["']?evidence["']?\]?\s*(?::|=)\s*(\(?)\s*)(["'])((?:\\.|(?!\3)[^\\]){12,}?)\3''')
NEXT_STR = re.compile(r'''(\s*)(["'])((?:\\.|(?!\2)[^\\])*)\2''')

# (9a) generic patterns (case-insensitive)
APPROX = r'(?:about |~ ?|≈ ?|ca\. )?'
TIME = r'(?:\d{4}-\d\d-\d\d[ T])?\d\d?:\d\d(?::\d\d)?Z?(?: ?\(?UTC\)?)?'
TIME_NP = r'(?:\d{4}-\d\d-\d\d[ T])?\d\d?:\d\d(?::\d\d)?Z?(?: UTC)?'   # the same without brackets
HM = r'\d+(?:[.,]\d+)? ?h(?:ours?)?(?: \d+ ?min(?:utes)?)?'
TN_AMT = r'\d+(?:[.,]\d+)? ?(?:h(?:ours?)?|min(?:utes?)?|mins)(?: \d+ ?min(?:utes?)?)?'
TN_APPROX = r'(?:about |around |ca\. |~ ?|≈ ?)?'
TIME_NOTE_REPL = '[time note withheld]'
DUE = [('deadline', re.compile(r'(?i)\b(?:final )?deadline(?: is|:)?\s*(?:\*\*)?' + APPROX + TIME + r'(?:\*\*)?'),
        '[deadline removed]'),
       ('milestone_time', re.compile(r'(?i)\b(M[12])(\*\*)?[ ,]*\(?(?:is )?due:? ?(?:by |at )?' + APPROX + TIME + r'\)?'),
        r'\1\2 [due time removed]'),
       ('milestone_by', re.compile(r'(?i)\b(M[12]\b[^\n()]{0,20}?)\b(?:by|before) ' + APPROX + TIME_NP),
        r'\1[due time removed]'),
       ('due', re.compile(r'(?i)\(?\b(?:is )?due:? (?:by |at )?' + APPROX + TIME + r'\)?'), '[due time removed]'),
       ('due_field', re.compile(r'''(?i)(["']due["']: ?)["']\d{4}-\d\d-\d\d(?:T\d\d:\d\d(?::\d\d)?Z?)?["']'''),
        r'\1"[due time removed]"'),
       ('time_remaining', re.compile(r'(?i)\btime remaining:? ' + APPROX + HM + r'\.?'), '[time remaining removed]'),
       ('time_left', re.compile(r'(?i)(?:\b(?:about|~|≈) ?)?\b' + HM + r' (?:left|remaining|remain(?:s|ed)?|to go)\b'),
        '[time remaining removed]'),
       # (9a, stricter time standard of the package) other amounts of time left, and the end of a referee's time budget
       ('time_note_left', re.compile(r'(?i)(?:\b(?:about|only|~|≈) ?)?\b' + TN_AMT + r'(?: (?:are|is))? (?:left|remaining|remain(?:s|ed)?|to go)\b'),
        TIME_NOTE_REPL),
       ('time_note_budget', re.compile(r'(?i)\b(?:the )?budget (?:ends?|until) ' + TN_APPROX + TIME_NP), TIME_NOTE_REPL),
       ('time_note_budget_until', re.compile(r'(?i)(\bbudget\b[^.\n()]{0,30}\()until ' + TN_APPROX + TIME_NP + r'(?=\))'),
        r'\1' + TIME_NOTE_REPL),
       # (9a, the same, final check of the package) the end of a time box or of a time budget given as a clock time, and
       # what is left of a referee's time budget
       ('time_note_until', re.compile(r'(?i)\buntil (?:roughly|about|around|ca\.) ' + TIME_NP), TIME_NOTE_REPL),
       ('time_note_box_until', re.compile(r'(?i)\b(time box:? )until ' + TN_APPROX + TIME_NP), r'\1' + TIME_NOTE_REPL),
       ('time_note_by', re.compile(r'(?i)\b(stop|decision|files finished|files updated) by ' + TN_APPROX + TIME_NP),
        r'\1 ' + TIME_NOTE_REPL),
       ('time_note_available', re.compile(r'(?i)\bmost of the \d+ minutes is still available'), TIME_NOTE_REPL),
       # (9a, the same, audit of the package) the end of a time box or of a referee's time budget given as a clock time, other wordings
       ('time_note_limit', re.compile(r'(?i)\b(with a (?:time )?limit of )' + TN_APPROX + TIME_NP), r'\1' + TIME_NOTE_REPL),
       ('time_note_so_about', re.compile(r'(?i)(\bminutes, )so (?:about |around |~ ?|≈ ?)' + TIME_NP), r'\1' + TIME_NOTE_REPL),
       ('time_note_budget_about', re.compile(r'(?i)\(budget (?:about |around |~ ?|≈ ?)' + TIME_NP + r'\)'), '(' + TIME_NOTE_REPL + ')'),
       ('time_note_hard_stop', re.compile(r'(?i)\bhard stop:? ' + TN_APPROX + TIME_NP), TIME_NOTE_REPL),
       ('time_note_before', re.compile(r'(?i)(\bcomplete it )before ' + TN_APPROX + TIME_NP), r'\1' + TIME_NOTE_REPL)]
TIMING_REPL = {'timing': '[timing rule removed]', 'due_time': '[due time removed]',
               'rule': '[rule of the runner instructions removed]',
               'clause': '[rule of the runner instructions removed]', 'log_clause': '', 'due_last': '[due time removed]',
               'ms_marker': MS_REPL, 'ms_drop': '', 'plan': W9_REPL}
SUFFIX = re.compile(r' (?:at|since) ' + APPROX + TIME_NP)   # a clock time after a phrase of kind due_time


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


def find_all(s, w, n, h):
    """start positions of the piece (first words w, length n, sha256 h) in s"""
    out, i = [], s.find(w)
    while i >= 0:
        if _sha(s[i:i + n]) == h:
            out.append(i)
            i = s.find(w, i + n)
        else:
            i = s.find(w, i + 1)
    return out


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
RULES = json.load(open(a[a.index('--rules') + 1]))
HOOK = {k: tuple(v) for k, v in RULES['hook'].items()}
MEMO = [tuple(m) for m in RULES['memo']]   # (first word, length, sha256, kind, 30, sha256 of the first 30 characters)
RULE_CL = set(RULES['rule_clauses'])
PLAN_H = set(RULES['plan'])
TIM_ALL = RULES['timing'] + RULES['milestone']
TIM = {e['sha']: (e['n'], e['kind']) for e in TIM_ALL}
TIM1 = {e['sha'] for e in TIM_ALL if e['n'] == 1}
TFIRST = {e['first'] for e in TIM_ALL if e['n'] > 1}
TFIRST2 = {e['first2'] for e in TIM_ALL if e['n'] > 1}
TLENS = sorted({e['n'] for e in TIM_ALL if e['n'] > 1}, reverse=True)
ABS_FIRST = {e['first'] for e in RULES['milestone_absent']}
ABS = {e['sha'] for e in RULES['milestone_absent']}
FIRST_MEMO = {}
cnt = Counter()
LOG = open(a[a.index('--log') + 1], 'w', encoding='utf-8') if '--log' in a else None   # internal check: the removed texts
CUR = ['']


def log(kind, old):
    if LOG:
        LOG.write(json.dumps({'t': CUR[0], 'kind': kind, 'old': old}, ensure_ascii=False) + '\n')


# (2) Stop hook
def hook_spans(s):
    """(start, end, kind) of each copy of a Stop-hook text in s, start extended over a 'Time remaining: ...' before it."""
    out = []
    for kind, (w, n, h) in HOOK.items():
        for i in find_all(s, w, n, h):
            b = i
            for m in HOOK_TIME.finditer(s, max(0, i - 40), i):
                if m.end() == i:
                    b = m.start()
            out.append((b, i + n, kind))
    return sorted(out)


def scrub_hook_copies(x):
    sp = hook_spans(x)
    if not sp:
        return x
    parts, k = [], 0
    for b, e, kind in sp:
        parts += [x[k:b], HOOK_COPY_REPL.format(n=e - b)]
        cnt['hook_copies_removed:' + kind] += 1
        cnt['hook_copy_chars_removed'] += e - b
        k = e
    return ''.join(parts) + x[k:]


# (3) summaries
def scrub_summary(x):
    if SEC1 in x and SEC6 in x:
        for sec, nxt, repl, key in ((SEC1, '\n## 2.', SEC1_REPL, 'sec1'), (SEC6, '\n## 7', SEC6_REPL, 'sec6'),
                                    (SEC7, '\n## 8', SEC7_REPL, 'sec7')):
            assert x.count(sec) == 1, sec
            i = x.index(sec) + len(sec)
            j = x.index(nxt, i)
            cnt[key + '_removed'] += 1
            cnt[key + '_chars_removed'] += j - i
            x = x[:i] + repl.format(n=j - i) + x[j:].lstrip('\n')
        assert x.count(SEC9) == 1
        i = x.index(SEC9) + len(SEC9)
        j = x.rindex(SEC9_END)
        assert j > i and len(x) - j < 1000, (len(x), j)
        cnt['sec9_removed'] += 1
        cnt['sec9_chars_removed'] += j - i
        x = x[:i] + SEC9_REPL.format(n=j - i) + x[j:].lstrip('\n')
    return x


def repl_all(tmpl, key):
    def f(x):
        cnt[key + '_strings_replaced'] += 1
        cnt[key + '_chars_removed'] += len(x)
        return tmpl.format(n=len(x))
    return f


# (5) command line
def scrub_cmd(x):
    if CMD_MARK in x:
        def rep(m):
            cnt['cmdline_chars_removed'] += len(m.group(0)) - len(m.group(1) or '') - len(m.group(2))
            return (m.group(1) or '') + m.group(2) + CMD_REPL
        y, k = LINE.subn(rep, x)
        cnt['cmdline_lines_removed'] += k
        return y
    return x


# (6) memory notes
def memo_spans(s, prefix=False):
    out = []
    for w, n, h, kind, n30, h30 in MEMO:
        for i in (find_all(s, w, n30, h30) if prefix else find_all(s, w, n, h)):
            out.append((i, i + n, kind))
    return sorted(out)


def scrub_memo(x):
    sp = memo_spans(x)
    if not sp:
        return x
    parts, k = [], 0
    for b, e, kind in sp:
        assert b >= k
        parts += [x[k:b], MEMO_REPL[kind]]
        cnt['memo_removed:' + kind] += 1
        cnt['memo_chars_removed'] += e - b
        log('memo', x[b:e])
        k = e
    return ''.join(parts) + x[k:]


def norm(s):
    return ' '.join(W.findall(s.lower()))


# (7) rule clauses
SEP = re.compile(r'(?<=[.;:,!?])\s+|[\n\t]')


def clauses(s):
    out, i = [], 0
    for m in SEP.finditer(s):
        out.append((i, m.start()))
        i = m.end()
    out.append((i, len(s)))
    return [(p, q) for p, q in out if q > p]


def clause_hits(x):
    return [(p, q) for p, q in clauses(x) if len(W.findall(x[p:q])) >= 2 and _sha(norm(x[p:q])) in RULE_CL]


def scrub_rules(x):
    if len(x) < 10:
        return x
    hits = clause_hits(x)
    if not hits:
        return x
    parts, k = [], 0
    for p, q in hits:
        c = x[p:q]
        lead = len(c) - len(c.lstrip('(*"\'`>- '))   # the brackets, quotation and markup around the words are kept
        t = len(c.rstrip('.;:,!?)*"\'` '))
        parts += [x[k:p + lead], RULES_REPL]
        cnt['rule_clauses_removed'] += 1
        log('rule', c[lead:t])
        k = p + t
    y = ''.join(parts) + x[k:]
    y = re.sub(re.escape(RULES_REPL) + r'(?:[,;]? ' + re.escape(RULES_REPL) + r')+', RULES_REPL, y)
    return y


# (8) milestone evidence
def evid_spans(x):
    out = []
    for m in EVID.finditer(x):
        if not MS_NEAR.search(x, max(0, m.start() - MS_CTX), m.start()) or m.group(4) == MS_REPL:
            continue
        out.append((m.start(4), m.end(4)))
        if m.group(2):   # a string in brackets, possibly followed by more strings ("..." "...")
            k = m.end()
            while True:
                n = NEXT_STR.match(x, k)
                if not n:
                    break
                out.append((n.start(3), n.end(3)))
                k = n.end()
    return out


def scrub_evid(x):
    if 'evidence' not in x:
        return x
    sp = [(p, q) for p, q in evid_spans(x) if x[p:q] != MS_REPL and q > p]
    if not sp:
        return x
    parts, k = [], 0
    for p, q in sp:
        parts += [x[k:p], MS_REPL]
        cnt['milestone_evidence_removed'] += 1
        log('evidence', x[p:q])
        k = q
    return ''.join(parts) + x[k:]


# (9) due times and timing rules
def scrub_due(x):
    if len(x) < 8:
        return x
    for name, rx, rep in DUE:
        for m in rx.finditer(x):
            log('due:' + name, x[max(0, m.start() - 60):m.end() + 20])
        x, k = rx.subn(rep, x)
        cnt['due:' + name] += k
    return x


def first_ok(t):
    v = FIRST_MEMO.get(t)
    if v is None:
        h = _sha(t)
        v = FIRST_MEMO[t] = (h in TIM1, h in TFIRST, h in ABS_FIRST)
    return v


def timing_spans(x):
    """(start, end, kind) of the phrases of step 9b in x (as in the PC-6437 package)"""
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
        if 1 < n <= 3 and any(not re.fullmatch(r'\s+|-', x[ws[p].end():ws[p + 1].start()]) for p in range(i, i + n - 1)):
            i += 1   # the words of a short phrase are separated by white space or a hyphen only
            continue
        if low[i + n - 1] == 'due' and ((i + n < len(low) and low[i + n] == 'to') or
                                         x[ws[i + n - 1].start() - 1:ws[i + n - 1].start()] == '['):
            i += 1
            continue
        b, e = ws[i].start(), ws[i + n - 1].end()

        def gap(p):
            return x[ws[p].end():ws[p + 1].start()] == ' '
        if kind == 'timing':
            j = i
            if j >= 2 and low[j - 2] == 'at' and low[j - 1] == 'least' and gap(j - 2) and gap(j - 1):
                j -= 2
            if j >= 1 and low[j - 1] in ('and', 'then') and gap(j - 1):
                j -= 1
            b = ws[j].start()
        elif kind == 'due_time':
            if i >= 1 and low[i - 1] == 'is' and gap(i - 1):
                b = ws[i - 1].start()
            m = SUFFIX.match(x, e)
            if m:
                e = m.end()
        elif kind == 'log_clause':
            k = b
            while k > 0 and x[k - 1] == ' ':
                k -= 1
            if k > 0 and x[k - 1] in ';,':
                b = k - 1
        elif kind == 'clause' and x[e:e + 1] == '.':
            e += 1
        elif kind == 'due_last':
            b = ws[i + n - 1].start()
        elif kind == 'ms_drop':
            if b > 0 and x[b - 1] == '(' and x[e:e + 1] == ')':
                b, e = b - 1, e + 1
                if b > 0 and x[b - 1] == ' ':
                    b -= 1
            elif x[e:e + 1] == ' ':
                e += 1
        out.append((b, e, kind))
        i += n
    return out


def scrub_timing(x):
    if len(x) < 5:
        return x
    sp = timing_spans(x)
    if not sp:
        return x
    out, last = [], 0
    for b, e, kind in sp:
        out += [x[last:b], TIMING_REPL[kind]]
        key = ('milestone:' if kind.startswith('ms_') else 'plan:' if kind == 'plan' else 'timing:') + kind
        cnt[key] += 1
        log(key, x[max(0, b - 60):e + 20])
        last = e
    return ''.join(out) + x[last:]


def has_absent(x):
    low = [m.group(0).lower() for m in W.finditer(x)]
    return any(first_ok(low[i])[2] and _sha(low[i] + ' ' + low[i + 1]) in ABS for i in range(len(low) - 1))


# (10) plan lines
def sentences(line):
    out, i = [], 0
    for m in re.finditer(r'(?<=[.;!?])\s+(?=[A-Z(`*"\-])', line):
        out.append(line[i:m.start()])
        i = m.end()
    out.append(line[i:])
    return out


def scrub_plan(x):
    if len(x) <= 20 or not PLAN_H:
        return x
    L, changed = [], False
    for ln in x.split('\n'):
        if len(ln.strip()) > 20 and _sha(norm(ln)) in PLAN_H:
            cnt['plan_lines_removed'] += 1
            log('plan', ln)
            L.append(W9_REPL)
            changed = True
            continue
        keep, prev, lc = [], None, False
        for st in sentences(ln):
            if len(st.strip()) > 20 and _sha(norm(st)) in PLAN_H:
                cnt['plan_sentences_removed'] += 1
                log('plan', st)
                lc = True
                if prev != W9_REPL:
                    keep.append(W9_REPL)
                prev = W9_REPL
            else:
                keep.append(st)
                prev = None
        changed |= lc
        L.append(' '.join(keep) if lc else ln)
    return '\n'.join(L) if changed else x


def has_plan(x):
    for ln in x.split('\n'):
        if len(ln.strip()) > 20 and _sha(norm(ln)) in PLAN_H:
            return True
        if any(len(st.strip()) > 20 and _sha(norm(st)) in PLAN_H for st in sentences(ln)):
            return True
    return False


# (11) word windows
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
    return [(ws[p].start(), ws[q - 1].end(), q - p) for p, q in runs]


def w9_runs(x):
    return windows(x, 9, W9) if len(x) >= 30 else []


QOPEN, QCLOSE = '"\u201c', '"\u201d'
QUOTE = re.compile(r'(?<!")["\u201c]([^"\u201c\u201d\n]{20,1500})["\u201d](?!")')
Q6_SHARE = 0.5   # a quotation is removed if at least this share of its words lies in 6-word windows of the instructions


def quoted(x, p, q):
    i = max(x.rfind(c, 0, p) for c in QOPEN)
    j = min([k for k in (x.find(c, q) for c in QCLOSE) if k >= 0] or [-1])
    if i < 0 or j < 0 or j - i > 1500 or '\n' in x[i:p] or '\n' in x[q:j]:
        return p, q
    if any(c in x[i + 1:p] + x[q:j] for c in QOPEN + QCLOSE):
        return p, q
    return i + 1, j


def scrub_quotes(x):
    if len(x) < 30 or ('"' not in x and '\u201c' not in x):
        return x
    out, last, k = [], 0, 0
    for m in QUOTE.finditer(x):
        q = m.group(1)
        sp = windows(q, 6, W6)
        if sp and sum(k for _, _, k in sp) >= Q6_SHARE * len(W.findall(q)):
            out += [x[last:m.start(1)], W9_REPL]
            last = m.end(1)
            k += 1
            cnt['quote6_words_removed'] += len(W.findall(m.group(1)))
            log('quote6', m.group(1))
    if not k:
        return x
    cnt['quote6_removed'] += k
    return ''.join(out) + x[last:]


def scrub_w9(x):
    sp = w9_runs(x)
    if not sp:
        return x
    ex = []
    for p, q, k in sp:
        p2, q2 = quoted(x, p, q)
        cnt['w9_quotes_widened'] += (p2, q2) != (p, q)
        if ex and p2 <= ex[-1][1]:
            ex[-1] = (ex[-1][0], max(q2, ex[-1][1]), ex[-1][2] + k)
        else:
            ex.append((p2, q2, k))
    out, last = [], 0
    for p, q, k in ex:
        out += [x[last:p], W9_REPL]
        cnt['w9_runs_removed'] += 1
        log('w9', x[p:q])
        cnt['w9_words_removed'] += k
        cnt['w9_chars_removed'] += q - p
        last = q
    return ''.join(out) + x[last:]


# (12) addresses (as in the PC-6437 package)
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


KEEP_TYPES = ('user', 'assistant', 'system', 'attachment')


def converted(d):
    return d.get('type') in ('user', 'assistant', 'system') or \
        (d.get('type') == 'attachment' and (d.get('attachment') or {}).get('type') == 'queued_command')


def rtype(d):
    return str(d.get('type')) + (':' + d['subtype'] if d.get('subtype') else '') + \
        (':' + str(d['attachment'].get('type', '')) if d.get('type') == 'attachment' else '') + \
        (':compaction_summary' if d.get('isCompactSummary') else '')


self_records, hook_records = [], []
with gzip.open(src, 'rt', encoding='utf-8') as f, gzip.open(dst, 'wt', encoding='utf-8') as out:
    for line in f:
        d = json.loads(line)
        cnt['records'] += 1
        CUR[0] = f'{cnt["records"] - 1} {d.get("timestamp")} {rtype(d) if isinstance(d.get("type"), str) else ""}'
        msg = d.get('message') if isinstance(d.get('message'), dict) else {}
        c = msg.get('content')
        if isinstance(c, list) and len(c) == 1 and isinstance(c[0], dict) and c[0].get('type') == 'text':
            c = c[0].get('text')
        if main and d.get('type') == 'user' and isinstance(c, str) and is_start(c):
            cnt['runner_prompt_dropped'] += 1
            cnt['runner_prompt_chars'] += len(c)
            continue
        if main and d.get('type') == 'user' and isinstance(msg.get('content'), str) and msg['content'].startswith(HOOK_HEAD):
            t = msg['content']
            sp = hook_spans(t)
            assert len(sp) == 1 and sp[0][:2] == (len(HOOK_HEAD), len(t)), d.get('timestamp')
            msg['content'] = HOOK_HEAD + HOOK_REPL.format(kind=HOOK_KIND[sp[0][2]], n=len(t) - len(HOOK_HEAD))
            cnt['hook_messages_replaced:' + sp[0][2]] += 1
            cnt['hook_message_chars_removed'] += len(t) - len(HOOK_HEAD)
            hook_records.append({'timestamp': d.get('timestamp'), 'kind': sp[0][2]})
        if main and d.get('type') == 'user' and d.get('isCompactSummary'):
            before = cnt['sec1_removed']
            d = walk(d, scrub_summary)
            assert cnt['sec1_removed'] == before + 1 and cnt['sec6_removed'] == before + 1 and \
                cnt['sec7_removed'] == before + 1 and cnt['sec9_removed'] == before + 1, d.get('timestamp')
            cnt['summaries'] += 1
        if main and d.get('type') == 'user' and isinstance(msg.get('content'), list):
            for b in d['message']['content']:
                if isinstance(b, dict) and b.get('type') == 'tool_result' and b.get('tool_use_id') in SELF_IDS:
                    f_ = repl_all(SELF_REPL, 'self')
                    b['content'] = walk(b['content'], f_)
                    if 'toolUseResult' in d:
                        d['toolUseResult'] = walk(d['toolUseResult'], f_)
                    self_records.append(d.get('timestamp'))
        s = json.dumps(d, ensure_ascii=False)
        if d.get('type') in KEEP_TYPES and '\\\\' in s:
            before = cnt['addr_chars_removed']
            d = walk(d, scrub_addr)
            if cnt['addr_chars_removed'] > before:
                cnt['addr_records:' + str(d.get('type'))] += 1
        if any(hook_spans(x) for x in strings(d)):
            d = walk(d, scrub_hook_copies)
            cnt['hook_copy_records:' + rtype(d)] += 1
        if CMD_MARK in s:
            before = cnt['cmdline_lines_removed']
            d = walk(d, scrub_cmd)
            if cnt['cmdline_lines_removed'] > before:
                cnt['cmdline_records:' + rtype(d)] += 1
        if any(memo_spans(x) for x in strings(d)):
            d = walk(d, scrub_memo)
            cnt['memo_records:' + rtype(d)] += 1
        if converted(d):
            d = walk(d, scrub_rules)
            d = walk(d, scrub_evid)
            d = walk(d, scrub_plan)
            d = walk(d, scrub_due)
            d = walk(d, scrub_timing)
            d = walk(d, scrub_quotes)
            d = walk(d, scrub_w9)
        line = json.dumps(d, ensure_ascii=False)
        out.write(line + '\n')
        if d.get('type') not in KEEP_TYPES:
            cnt['unchecked:' + str(d.get('type'))] += 1
            continue
        assert not has_prompt(line), (d.get('type'), d.get('timestamp'))
        assert CMD_MARK not in line, d.get('timestamp')
        for st in strings(d):
            assert not (has_prompt(st) or hook_spans(st) or memo_spans(st, prefix=True)), (d.get('type'), d.get('timestamp'))
            if converted(d):
                assert not w9_runs(st), (d.get('type'), d.get('timestamp'))
                assert not clause_hits(st), d.get('timestamp')
                assert not timing_spans(st), d.get('timestamp')
                assert not has_plan(st), d.get('timestamp')
                assert not [1 for p, q in evid_spans(st) if st[p:q] != MS_REPL and q > p], d.get('timestamp')
                assert not has_absent(st), d.get('timestamp')
if main:
    assert cnt['runner_prompt_dropped'] == 1, dict(cnt)
    assert cnt['summaries'] == N_SUMMARIES and cnt['sec1_removed'] == N_SUMMARIES and cnt['sec6_removed'] == N_SUMMARIES \
        and cnt['sec7_removed'] == N_SUMMARIES and cnt['sec9_removed'] == N_SUMMARIES, dict(cnt)
    assert len(self_records) == 4, self_records
    assert sum(v for k, v in cnt.items() if k.startswith('hook_messages_replaced:')) == N_HOOK, dict(cnt)
res = dict(cnt)
res['self_records'] = self_records
res['hook_records'] = hook_records
json.dump(res, open(cnt_path, 'w'), indent=1)
print(json.dumps(res))
