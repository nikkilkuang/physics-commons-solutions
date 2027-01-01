#!/usr/bin/env python3
"""Prepare one redacted Claude Code session file of the PC-6469 v2 run before runner/pctrace_prep.py.

  python3 -I pre_prep.py <redacted.jsonl.gz> <out.jsonl.gz> <counts.json> --w9 <hashes.json> [--main]

Adapted from the pre_prep.py of the PC-7363 package (which follows PC-8758, PC-4933, PC-3687, PC-4321 and PC-2878). Changed
here: this run was not restarted, so there is no restart message to replace; the compaction summaries are cut at the
headings of their sections 2 and 7 by name; the memory folder of this run is empty, so only tool outputs that show a
memory note are replaced. Every pattern for deadlines, due times, labels of intermediate steps with their due times and
the status cadence is case-insensitive and is applied to every converted record. No runner-prompt text is kept, verbatim
or restated. So that this file holds none of the wording of the runner's instructions, every passage is recognised by its
place, by a generic pattern, or by the length and sha256 of a piece of text, never by the text itself; it holds no clock
time either (the clock times of the deadline and of the due times are given as sha256 in --w9).

1. (--main) Drop the runner prompt: the first user message of the main session is the task prompt of the runner, which
   is not published. The user record whose content is a string beginning with its opening sentence (length PROMPT_LEN,
   sha256 PROMPT_SHA256) is dropped (asserted: exactly one).
2. Compaction summaries (main: asserted N_SUMMARIES; subagents: every summary). (a) The body of section "6. All user
   messages", up to the heading "7. Pending Tasks", copies the runner prompt and the Stop-hook messages (in a subagent:
   the brief of the main agent): replaced by SEC6_REPL. (b) The body of section "1. Primary
   Request and Intent", up to the heading "2. Key Technical Concepts", restates the runner prompt (in a subagent: the
   brief): replaced by INTENT_REPL. The run's state is also in sections 7 to 9, which are kept. (c) In the rest of each summary, every
   sentence that contains a 4-word window of the instruction files that is not in the public text (task.md and the problem
   title with its number), is not part of the run's own write-up (solution.md, README.md) and has no digit or
   non-ASCII letter, or one of a few short phrases of the instructions (sha256 in --w9), is replaced by SENT_REPL.
3. (Not used in this run: the runner did not restart the agent, so there is no restart message.)
4. The runner's process command line: some process listings (ps) show the runner's own process `claude -p <message>
   <runner options>`. In every string value of every record, each line that contains CMD_MARK is replaced by CMD_REPL,
   keeping a leading process id if there is one.
5. The focus note of the stop hook: the runner's stop hook appends a focus note, read from a file of the runner, to its
   "Time remaining" message. Every copy of the note (length and sha256, FOCUS) in every string value is replaced by
   FOCUS_REPL; afterwards neither its first nor its last 40 characters occur (asserted). The generic text of the hook
   messages (the time remaining and the general requests of the hook's template) is kept.
6. Memory notes (main and subagents): a memory note (front matter "---\\nname: <note>\\n...---\\n") would restate the
   runner instructions; this run wrote none, the step is kept as a guard. In every string value, everything after the name line of each
   note, up to the end of the heredoc that writes it (any delimiter), the front matter of the next note, or the end of the
   string, is replaced by MEMO_REPL; and the tool result of every tool call whose input names a file in the memory folder
   of the session is replaced by MEMO_READ_REPL if it shows a memory note (in this run the folder is empty: none).
7. Remaining words of the runner's instructions: in every string value of the records that are converted (user,
   assistant, system, and attachments of type queued_command), (a) every double-quoted passage on one line (at most 1500
   characters) that contains a 6-word window of the runner's instruction files (the prompt, its template and the focus note) that does not occur in the public text is replaced by W9_REPL inside the quotation marks,
   and so is every such passage whose words are one of a few short phrases of these files (sha256 in --w9, key sha256_qshort),
   and (b) every maximal run of words covered by 9-word windows of these files that do not occur in the public text is
   replaced by W9_REPL (widened to the enclosing quotation, as in (a)). Words are \\w+ runs and, separately, runs of letters and digits only
   (so that a_b counts as two words); both are checked. Afterwards no such 9-word window is left (asserted).
8. The plan's statement of the target: the lines below a heading of plan.md whose words have one of the sha256 in --w9
   (key sha256_head), wherever the plan is shown or written, up to the next heading or blank line, are replaced by
   TARGET_REPL; afterwards so is every line that holds one of a few phrases of that statement (sha256 in --w9, key
   sha256_tline), where a part of the plan is shown without its heading.
9. In every converted record: lines or sentences that note the rules of the runner for the tool environment (a few 2- to
   4-word phrases, sha256 in --w9, key sha256_env, each with its unit) are replaced by ENV_REPL; the run's restatements of
   the target or fallback of its instructions inside its own sentences (from a phrase of 3 to 5 words, key sha256_clause,
   to the end of the clause) by CLAUSE_REPL; the run's mentions of a citation count that it took from its instructions, and
   of where that count came from (phrases of 2 to 7 words, key sha256_oa, each with its unit: the sentence, the rest of
   the sentence, or the clause) by OA_REPL; the run's restatements of other rules of its instructions (phrases of 2 to 7
   words, key sha256_rule) by RULE_REPL; printed deadlines (pattern DEADLINE) and times relative to the deadline ("N hours
   ahead of its deadline", DEADREL) by "[deadline removed]"; labels of intermediate steps written with a due time
   (a step label followed by "(HH:MM UTC)" or "(due HH:MM UTC)", pattern MSDUE) by MSDUE_REPL; due times in status.json ('due' fields in JSON
   or Python quoting, DUEJ, and as a keyword argument due="...", DUEK; label and due time printed as a pair, a label in quotes, a comma and a quoted date and time, DUEL), in the text ("due HH:MM",
   "due before ~HH:MM UTC", pattern DUE) and for the next status update ("next update before ~HH:MM", "refresh status.json
   before ~HH:MM UTC", STDUE) by "[due time removed]"; a clock time after "before", "by" or "until" (HMCTX) that is the
   clock time of the deadline or of a due time (sha256 in --w9, keys sha256_deadline_hm and sha256_due_hm) by
   "[deadline removed]" or "[due time removed]"; the status cadence (pattern CADENCE) by "[cadence removed]"; the time
   remaining: the value after "Time remaining:" (the time-remaining line of the stop hook, TLHOOK) and the run's own
   printouts of the time left (a duration in hours or minutes followed by "left", "remaining", "remain", "to go" or "to
   spare", or "remaining" followed by a duration, TLEFT) by "[time remaining removed]". All patterns are case-insensitive.
Afterwards (asserted on every record of type user, assistant, system or attachment): neither the opening sentence of
the runner prompt, nor the focus note or its first or last 40 characters, nor the command-line
mark occurs; in the converted records none of the patterns of 7 and 9 matches. The other internal records are not
converted (trace_filter.py drops them). Every other record is copied unchanged (re-serialized as JSON).
"""
import gzip, hashlib, json, re, sys
from collections import Counter

PROMPT_LEN = 73   # the opening sentence of the runner prompt: its length and sha256 (UTF-8); same sentence as in PC-3687 and PC-4933
PROMPT_SHA256 = 'e208916b5324dae28a066c0ec45dee5379f1fe9aa46e273fc40ca67d34ab8b48'
PROMPT_WORDS = 'You are '   # its first two words, where the search starts
FOCUS = ('Work on ', 316, '3f5208ef7c09c40858966c4b0dccdd5eeb932c3962f34d3d1533587ff19ac692')   # (first words, length, sha256)
FOCUS_HEAD = ('Work on ', 40, 'a5480e75967d922d62e157cb03a324ad6a8aff0d7fd21afbdfe0e1d688f51fb4')   # its first 40 characters
FOCUS_TAIL = ('uctio', 40, 'b3903977fb9aa2b045b26baa6d3805a907b7403ae5229b6c059d6e71a1f0958c')      # its last 40 characters
CMD_MARK = 'claude -p '
N_SUMMARIES = 22
W = re.compile(r'\w+', re.U)
WA = re.compile(r'[^\W_]+', re.U)   # letters and digits only: 'm_B' is two words

SEC6_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: it copies the user '
             'messages of the session, that is, the runner prompt and the Stop-hook messages, which are not published '
             '({n:,} characters removed).]\n\n')
SEC6_REPL_SUB = ('\n\n[The body of this section of the compaction summary is removed for the publication: it copies the user '
                 'messages of this subagent session, that is, the brief of the main agent, which is the first message of this '
                 'record ({n:,} characters removed).]\n\n')
INTENT_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: it restates the runner '
               'prompt, which is not published (the task as given, the budget and deadline, the intermediate steps, the target and '
               'deliverables, how often status.json is updated), and standing notices of the tool environment; the state of '
               'the work is also given in sections 7 to 9 ({n:,} characters removed).]\n\n')
INTENT_REPL_SUB = ('\n\n[The body of this section of the compaction summary is removed for the publication: it restates the brief '
                   'of the main agent, which is the first message of this record ({n:,} characters removed).]\n\n')
T_HM = r'(?:\d{4}-\d\d-\d\d[ T])?\d\d?:\d\d(?::\d\d)?(?:\.\d+)?Z?(?:\s?\(?UTC\)?)?'
DEADLINE = re.compile(r'\bdeadline\b(?:\s+is)?(?:\s+unchanged)?:?\s*(?:\*\*)?(?:at\s+|of\s+)?(?:about\s+|~\s?)?' + T_HM + r'(?:\*\*)?', re.I)
DUE = re.compile(r'\(?\bdue\s+(?:by\s+|at\s+|before\s+|around\s+|in\s+)?(?:about\s+|\u2248\s?|~\s?)?' + T_HM + r'\)?', re.I)
MSDUE = re.compile(r'\bM[12]\s*\((?:due\s*)?(?:by\s+|at\s+|before\s+)?(?:about\s+|\u2248\s?|~\s?)?' + T_HM + r'\)', re.I)
CADENCE = re.compile(r'\b(?:(?:and|then)\s+)?(?:at\s+least\s+)?(?:hourly|once\s+(?:an|per|every)\s+hour)\b', re.I)
DUEJ = re.compile(r'(\\*["\']due\\*["\']\s*:\s*\\*["\'])[^"\'\\\n]{1,40}(?=\\*["\'])', re.I)
DUEK = re.compile(r'(\bdue\s*=\s*\\*["\'])[^"\'\\\n]{1,40}(?=\\*["\'])', re.I)
DUEL = re.compile(r'(\\*["\']M\d\\*["\']\s*[,:]\s*\\*["\'])\d{4}-\d\d-\d\d[T ]\d\d:\d\d(?::\d\d)?(?:\.\d+)?Z?(?=\\*["\'])', re.I)
STDUE = re.compile(r'(\b(?:next(?:\s+update)?|update(?:\s+again)?|refresh(?:\s+`?status\.json`?)?|status\.json`?)'
                   r'(?:\s+(?:hourly|once\s+(?:an|per|every)\s+hour))?(?:\s+|\s*\(\s*))'
                   r'(?:before|by)\s+(?:about\s+|\u2248\s?|~\s?)?' + T_HM, re.I)
TL_DUR = (r'(?:(?:~|\u2248)\s?|(?:about|approx\.?|around|roughly|only|under|some)\s+)?\d+(?:[.,]\d+)?\s?'
          r'(?:h|hrs?|hours?|min|mins|minutes?)\b(?:\s*\d+\s?(?:min|mins|minutes?)\b)?')
TLHOOK = re.compile(r'(\bTime\s+remaining:\s*)' + TL_DUR, re.I)
TLEFT = re.compile(TL_DUR + r'\s+(?:left|remaining|remain|to\s+go|to\s+spare)\b|\bremaining\s+' + TL_DUR, re.I)
TL_REPL = '[time remaining removed]'
HMCTX = re.compile(r'\b(before|by|until)\s+(?:about\s+|\u2248\s?|~\s?)?(\d\d?:\d\d)(?::\d\d)?(?:\s?\(?UTC\)?)?', re.I)
DEADREL = re.compile(r'\b(?:\w+|\d+(?:\.\d+)?)\s+(?:hours?|h|minutes?|min)\s+(?:ahead\s+of|before|after|past|behind)\s+'
                     r'(?:its|the|my|their)\s+deadline\b', re.I)
MSDUE_REPL = '[label and due time of an intermediate step removed]'
RULE_REPL = "[words removed for the publication: a reference to the run's instructions]"
CMD_REPL = '[command line of the runner process removed: it holds the runner\'s message and options]'
FOCUS_REPL = '[focus note of the stop hook removed: it is part of the runner instructions, which are not published]'
MEMO_REPL = ('[Removed for the publication: the description and body of this memory note of the run ({n:,} characters); '
             'the note restates the runner instructions.]')
MEMO = re.compile(r'---\r?\n(?:name: [a-z0-9-]+)\r?\n')   # start of the front matter of a memory note, with its name line
HEREDOC = re.compile(r"<<-?\s*['\"]?([A-Za-z_][A-Za-z0-9_]*)['\"]?")
W9_REPL = '[words of the runner prompt removed]'
SENT_REPL = '[sentence removed for the publication: it restates the runner instructions]'
MEMO_READ_REPL = ('[Output removed for the publication: it shows a memory note of the run, which restates the runner '
                  'instructions.]')
TARGET_REPL = ("[Removed for the publication: the run's restatement of the aims set in its instructions; the question "
               "itself is in task.md.]")
ENV_REPL = '[words removed for the publication: a note on the rules of the runner for the tool environment]'
CLAUSE_REPL = "[words removed for the publication: the run's restatement of the aims set in its instructions]"
OA_REPL = "[words removed for the publication: a citation count that the run took from its instructions]"
MEMDIR = re.compile(r'\.claude/projects/[^\s\'"]*/memory(?:/|\b)')
LINE = re.compile(r'^(\s*\d+\s+)?(.*?)' + re.escape(CMD_MARK) + r'[^\n]*', re.M)
HEAD = re.compile(r'(?:(?<=\n)|(?<=\\n)|^)([ \t]*(?:\d+[-:\t][ \t]*)?#{1,6}[ \t]*)([^\n\\]{3,100})(\n|\\n)')

src, dst, cnt_path = sys.argv[1:4]
main = '--main' in sys.argv
WIN = json.load(open(sys.argv[sys.argv.index('--w9') + 1]))
W9 = set(WIN['sha256'])
W9A = set(WIN['sha256_alnum'])
W6 = set(WIN['sha256_w6'])
W4 = set(WIN['sha256_w4'])
WQ = set(WIN['sha256_qshort'])
WX = {}
for n, h in WIN['sha256_extra']:
    WX.setdefault(n, set()).add(h)
WE = {}
for n, h, u in WIN['sha256_env']:
    WE.setdefault((u, n), set()).add(h)
WR = {}
for n, h in WIN['sha256_rule']:
    WR.setdefault(n, set()).add(h)
WC = {}
for n, h in WIN['sha256_clause']:
    WC.setdefault(n, set()).add(h)
WH = set(WIN['sha256_head'])
WTL = {}
for n, h in WIN['sha256_tline']:
    WTL.setdefault(n, set()).add(h)
WO = {}
for n, h, u in WIN['sha256_oa']:
    WO.setdefault((u, n), set()).add(h)
WDL = set(WIN['sha256_deadline_hm'])   # the clock time (HH:MM) of the deadline
WDU = set(WIN['sha256_due_hm'])        # the clock times of the due times of the intermediate steps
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


def scrub_summary(x, sub):
    m6 = re.search(r'\n(?:## )?6\. All [Uu]ser [Mm]essages:?', x)
    if m6 is None:
        return x
    i = m6.end()
    j = re.compile(r'\n(?:## )?7\. Pending [Tt]asks').search(x, i).start()
    cnt['summary_sec6_removed'] += 1
    cnt['summary_sec6_chars'] += j - i
    x = x[:i] + (SEC6_REPL_SUB if sub else SEC6_REPL).format(n=j - i) + x[j:].lstrip('\n')
    m1 = re.search(r'\n?(?:## )?1\. Primary Request and Intent:?', x)
    i = m1.end()
    j = re.compile(r'\n(?:## )?2\. Key [Tt]echnical [Cc]oncepts').search(x, i).start()
    cnt['summary_intent_removed'] += 1
    cnt['summary_intent_chars'] += j - i
    x = x[:i] + (INTENT_REPL_SUB if sub else INTENT_REPL).format(n=j - i) + x[j:].lstrip('\n')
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


def scrub_piece(x, piece, repl, key):
    pos = find_all(x, piece)
    if not pos:
        return x
    out, last = [], 0
    for i in pos:
        out += [x[last:i], repl.format(n=piece[1])]
        last = i + piece[1]
    cnt[key] += len(pos)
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
        hd = list(HEREDOC.finditer(x, 0, m.start()))
        if hd:
            dl = hd[-1].group(1)
            e = re.compile(r'\n' + re.escape(dl) + r'(?:\n|$)').search(x, a)
            if e:
                ends.append(e.start() + 1)
        if k + 1 < len(ms):
            ends.append(ms[k + 1].start())
        b = min(ends)
        out += [x[last:a], MEMO_REPL.format(n=b - a) + ('\n' if b > a and x[b - 1] == '\n' else '')]
        cnt['memo_bodies_removed'] += 1
        cnt['memo_chars_removed'] += b - a
        last = b
    return ''.join(out) + x[last:]


def windows(x, k, H, rx=W):
    """character spans of the maximal runs of words covered by k-word windows in H"""
    ws = list(rx.finditer(x))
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
    return sorted(windows(x, 9, W9) + windows(x, 9, W9A, WA))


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
    """(7a) quoted passages that contain a 6-word window of the instructions (not in the public text)"""
    if len(x) < 30 or '"' not in x and '\u201c' not in x:
        return x
    out, last, k = [], 0, 0
    for m in QUOTE.finditer(x):
        short = _sha(' '.join(W.findall(m.group(1).lower()))) in WQ
        if short or windows(m.group(1), 6, W6):
            out += [x[last:m.start(1)], W9_REPL]
            last = m.end(1)
            k += 1
            if short:
                cnt['quote_short_removed'] += 1
            else:
                cnt['quote6_removed'] += 1
                cnt['quote6_words_removed'] += len(W.findall(m.group(1)))
    if not k:
        return x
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


BOUND = ('\n', '\\n', '. ', '; ', '? ', '! ')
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
            e = min(e, k + (0 if p in LBOUND else 1))
    return s, e


def line_span(x, a, b):
    """span of the line (up to a line break, or a written \\n in escaped text) of x that contains x[a:b]"""
    s = max([0] + [x.rfind(p, 0, a) + len(p) for p in LBOUND if x.rfind(p, 0, a) >= 0])
    e = min([len(x)] + [x.find(p, b) for p in LBOUND if x.find(p, b) >= 0])
    return s, e


CEND = (', ', '; ', ')', '"')


def clause(x, a, b):
    """span from x[a:b] to the end of its clause: the next comma, semicolon, closing parenthesis or double quotation
    mark, or the end of the sentence, without a final full stop or backslashes"""
    e = sentence(x, a, b)[1]
    for p in CEND:
        k = x.find(p, b)
        if 0 <= k < e:
            e = k
    while e > b and x[e - 1] in '.\\':
        e -= 1
    return a, e


SEND = ('. ', '.\n', '\n', '\\n', '? ', '! ')


def to_end(x, a, b, stops):
    """span from x[a:b] to the first of the stops after it, without a final full stop or backslashes"""
    e = min([len(x)] + [k for k in (x.find(p, b) for p in stops) if k >= 0])
    while e > b and x[e - 1] in '.\\':
        e -= 1
    return a, e


OA_UNIT = {'sent': sentence, 'clause': lambda x, a, b: to_end(x, a, b, (', ', '; ', ')')),
           'rest': lambda x, a, b: to_end(x, a, b, SEND + ('; ',)),
           'rest2': lambda x, a, b: to_end(x, a, b, SEND + (')', '"'))}


def replace_spans(x, spans, rep, key, unit=None):
    ex = []
    for a, b in sorted(unit(x, a, b) if unit else (a, b) for a, b in spans):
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


def sum_spans(x):
    sp = [(a, b) for a, b, _ in windows(x, 4, W4)]
    for k in WX:
        sp += [(a, b) for a, b, _ in windows(x, k, WX[k])]
    return sp


def scrub_sum_sent(x):
    """(2c) sentences of a compaction summary with a 4-word window (or a short phrase) of the instructions"""
    sp = sum_spans(x)
    return replace_spans(x, sp, SENT_REPL, 'summary_sentences_removed', sentence) if sp else x


def head_hit(h):
    return _sha(' '.join(w.lower() for w in W.findall(h))) in WH


def target_spans(x):
    """(8) spans of the lines below a target heading, up to the next heading or blank line"""
    out = []
    for m in HEAD.finditer(x):
        if not head_hit(m.group(2)):
            continue
        a = m.end()
        e = len(x)
        for rx in (r'(?:\n|\\n)[ \t]*(?:\d+[-:\t][ \t]*)?#', r'(?:\n|\\n)[ \t]*(?:\d+[-:\t])?[ \t]*(?:\n|\\n)'):
            mm = re.compile(rx).search(x, a)
            if mm:
                e = min(e, mm.start())
        if e > a and x[a:e] != TARGET_REPL:
            out.append((a, e))
    return out


def scrub_target(x):
    x = scrub_target_heads(x)
    for a, e in sorted({line_span(x, a, b) for k in sorted(WTL) for a, b, _ in windows(x, k, WTL[k])}, reverse=True):
        x = x[:a] + TARGET_REPL + x[e:]      # (8) a line of the target statement shown without its heading
        cnt['target_paragraphs_removed'] += 1
        cnt['target_chars_removed'] += e - a
    return x


def scrub_target_heads(x):
    sp = target_spans(x)
    if not sp:
        return x
    out, last = [], 0
    for a, e in sp:
        if a < last:
            continue
        out += [x[last:a], TARGET_REPL]
        cnt['target_paragraphs_removed'] += 1
        cnt['target_chars_removed'] += e - a
        last = e
    return ''.join(out) + x[last:]


def env_spans(x, units=('line', 'sentence')):
    return [(a, b) for (u, k), H in WE.items() if u in units for a, b, _ in windows(x, k, H)]


def rule_spans(x):
    return [(a, b) for k in sorted(WR) for a, b, _ in windows(x, k, WR[k])]


def oa_spans(x):
    return [(u, a, b) for (u, k), H in sorted(WO.items()) for a, b, _ in windows(x, k, H)]


def scrub_oa(x):
    sp = [OA_UNIT[u](x, a, b) for u, a, b in oa_spans(x)]
    return replace_spans(x, sp, OA_REPL, 'citation_count_removed') if sp else x


def clause_spans(x):
    return [(a, b) for k in sorted(WC) for a, b, _ in windows(x, k, WC[k])]


def sub_count(rx, rep, x, key, paren=False):
    def r(m):
        cnt[key] += 1
        return keep_paren(m, rep) if paren else rep
    return rx.sub(r, x)


def scrub_env(x):
    """(9) notes on the rules for the tool environment, restatements of rules, deadlines, due times, cadence"""
    sp = env_spans(x, ('line',))
    if sp:
        x = replace_spans(x, sp, ENV_REPL, 'env_sentences_removed', line_span)
    sp = env_spans(x, ('sentence',))
    if sp:
        x = replace_spans(x, sp, ENV_REPL, 'env_sentences_removed', sentence)
    x = scrub_oa(x)
    sp = clause_spans(x)
    if sp:
        x = replace_spans(x, sp, CLAUSE_REPL, 'target_clauses_removed', clause)
    sp = rule_spans(x)
    if sp:
        x = replace_spans(x, sp, RULE_REPL, 'rule_phrases_removed')
    def rj(m):
        cnt['due_json_removed'] += 1
        return m.group(1) + '[due time removed]'
    x = DUEJ.sub(rj, x)
    x = DUEK.sub(rj, x)
    x = DUEL.sub(rj, x)
    def close(m):
        r = m.group(0)[len(m.group(1)):]   # the removed part: keep a closing parenthesis that it took
        return ')' * max(0, r.count(')') - r.count('('))
    def rs(m):
        cnt['due_text_removed'] += 1
        return m.group(1) + '[due time removed]' + close(m)
    x = STDUE.sub(rs, x)
    def rh(m):
        h = _sha(m.group(2).zfill(5))
        if h in WDL or h in WDU:
            cnt['deadline_removed' if h in WDL else 'due_text_removed'] += 1
            return m.group(1) + (' [deadline removed]' if h in WDL else ' [due time removed]') + close(m)
        return m.group(0)
    x = HMCTX.sub(rh, x)
    x = sub_count(MSDUE, MSDUE_REPL, x, 'msdue_removed')
    x = sub_count(DEADLINE, '[deadline removed]', x, 'deadline_removed')
    x = sub_count(DEADREL, '[deadline removed]', x, 'deadline_removed')
    x = sub_count(DUE, '[due time removed]', x, 'due_text_removed', paren=True)
    x = sub_count(CADENCE, '[cadence removed]', x, 'cadence_text_removed')
    def rt(m):
        cnt['time_left_hook_removed'] += 1
        return m.group(1) + TL_REPL
    x = TLHOOK.sub(rt, x)
    x = sub_count(TLEFT, TL_REPL, x, 'time_left_text_removed')
    return x


def leftover(st):
    """the patterns of steps 7-9 that must not match after the scrub"""
    bad = []
    if w9_runs(st):
        bad.append('w9')
    if env_spans(st) or rule_spans(st) or clause_spans(st) or oa_spans(st):
        bad.append('env/rule/clause')
    if target_spans(st):
        bad.append('target')
    if any(_sha(' '.join(W.findall(m.group(1).lower()))) in WQ for m in QUOTE.finditer(st)):
        bad.append('qshort')
    for nm, rx in (('msdue', MSDUE), ('deadline', DEADLINE), ('deadline', DEADREL), ('due', DUE), ('due', STDUE),
                   ('due', DUEL), ('cadence', CADENCE), ('time left', TLHOOK), ('time left', TLEFT)):
        if rx.search(st):
            bad.append(nm)
    if any(_sha(m.group(2).zfill(5)) in WDL | WDU for m in HMCTX.finditer(st)):
        bad.append('hm')
    if (DUEJ.search(st.replace('[due time removed]', '')) or DUEK.search(st.replace('[due time removed]', ''))) and any(
            m.group(0)[len(m.group(1)):] != '[due time removed]' for rx in (DUEJ, DUEK) for m in rx.finditer(st)):
        bad.append('duej')
    return bad


def scrub_memread(d):
    """(6) tool results of tool calls that name a file in the memory folder"""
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
        if isinstance(it, dict) and it.get('type') == 'tool_result' and it.get('tool_use_id') in mem_ids and \
                MEMO.search(json.dumps(it.get('content'), ensure_ascii=False).replace('\\n', '\n')):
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
            d = walk(d, lambda x: scrub_summary(x, not main))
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
            d = walk(d, lambda x: scrub_piece(x, FOCUS, FOCUS_REPL, 'focus_notes_removed'))
            if cnt['focus_notes_removed'] > before:
                cnt['focus_records:' + rtype(d)] += 1
                if d.get('type') == 'user':
                    focus_records.append(d.get('timestamp'))
        if 'name: ' in s:
            d = walk(d, scrub_memo)
        if converted(d):
            d = walk(d, scrub_target)
            d = walk(d, scrub_env)
            before = cnt['w9_runs_removed'] + cnt['quote6_removed'] + cnt['quote_short_removed']
            d = walk(d, scrub_quotes)
            d = walk(d, scrub_w9)
            if cnt['w9_runs_removed'] + cnt['quote6_removed'] + cnt['quote_short_removed'] > before:
                w9_records.append({'type': d.get('type'), 'timestamp': d.get('timestamp'),
                                   'runs': cnt['w9_runs_removed'] + cnt['quote6_removed'] + cnt['quote_short_removed'] - before})
        line = json.dumps(d, ensure_ascii=False)
        out.write(line + '\n')
        if d.get('type') not in KEEP_TYPES:
            cnt['unchecked:' + str(d.get('type'))] += 1
            continue
        assert not has_prompt(line), (d.get('type'), d.get('timestamp'))
        assert CMD_MARK not in line
        for st in strings(d):
            assert not find_all(st, FOCUS), d.get('timestamp')
            assert not find_all(st, FOCUS_HEAD) and not find_all(st, FOCUS_TAIL), d.get('timestamp')
            assert not MEMO.search(st) or MEMO_REPL[:40] in st, d.get('timestamp')
            if converted(d):
                bad = leftover(st)
                assert not bad, (bad, d.get('type'), d.get('timestamp'))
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
