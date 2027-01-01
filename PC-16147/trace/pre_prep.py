#!/usr/bin/env python3
"""Prepare one redacted Claude Code session file of the PC-16147 v2 run before runner/pctrace_prep.py.

  python3 -I pre_prep.py <redacted.jsonl.gz> <out.jsonl.gz> <counts.json> --w9 <hashes.json> [--main]

Adapted from the pre_prep.py of the PC-4933 package (which follows PC-3687, PC-4321 and PC-2878). No runner-prompt text is kept,
verbatim or restated. So that this file holds none of the wording of the runner's instructions, every passage is
recognised by its place, by a generic pattern, or by the length and sha256 of a piece of text (or the sha256 of its
normalised words), never by the text itself.

1. (--main) Drop the runner prompt: the first user message of the main session is the task prompt of the runner, which
   is not published. The user record whose content is a string beginning with its opening sentence (length PROMPT_LEN,
   sha256 PROMPT_SHA256) is dropped (asserted: exactly one).
2. (--main) Compaction summaries (asserted: N_SUMMARIES). (a) The body of section "## 6. All user messages" (any case), up to the
   heading "## 7", copies the runner prompt and the Stop-hook messages: replaced by SEC6_REPL. (b) The body of section
   "## 1. Primary Request and Intent", up to the heading "## 2", restates the runner prompt (the task as given, the
   budget and deadline, the milestones and their due times, the target and the claim wording of the prompt, the cadence
   of status.json) and the standing notices of the tool environment: replaced by INTENT_REPL. The run's state is also in
   sections 7 to 9, which are kept. (c) In the rest of each summary, the deadline of the run, due times and the status
   cadence of the prompt are replaced by short markers (generic patterns PARA).
3. The runner's resume message (recognised by the sha256 of its opening words, RESUME) occurs nowhere (asserted; this
   run was not restarted).
4. The runner's process command line: some process listings (ps) show the runner's own process `claude -p <message>
   <runner options>`. In every string value of every record, each line that contains CMD_MARK is replaced by CMD_REPL,
   keeping a leading process id if there is one.
5. The focus note of the stop hook: the runner's stop hook appends a focus note, read from a file of the runner, to its
   "Time remaining" message. Every copy of the note (length and sha256, FOCUS) in every string value is replaced by
   FOCUS_REPL; afterwards neither its first nor its last 40 characters occur (asserted). The generic text of the hook
   messages (the time remaining and the general requests of the hook's template) is kept.
6. (--main; off for this run, MEMO_ON = False: it wrote no memory notes, and the skill text that it loaded has a front
   matter of the same form, which must not be removed) Memory notes: the run wrote memory notes (front matter "---\\nname: <note>\\n...---\\n"); the body of the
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
   Double-quoted passages that are part of a triple quotation mark (code docstrings) are not treated as quotations in
   (a); runs of 9 or more words in them are still removed by (b). The windows of a few public phrases that also occur in
   the prompt (the problem's title with its padded id, the posing paper's DOI, the definition of d_H and the geometry of
   the problem; public_phrases.txt) are not marked: make_w9.py is given task.md together with these phrases.
8. Sentences restating the run's operating instructions are replaced by markers (matched by hash).
9. Due times of the runner's milestones outside the compaction summaries (the run's plan.md and status.json printouts):
   "M1 due <time>", "M2 (due <time>)" and the "due" fields of status.json are replaced by MDUE_REPL (in every converted
   record). So are (MDUE2) the "due" fields as printed by Python or as "due: <time>", and the lines "M1 <time> ..." of a
   printout of them; the deadline of the run with its date ("deadline <date> <time>", the plan's milestone line) is
   replaced by DEADLINE_REPL. The two lines of the run's log.md that record a milestone as reached (MSTONE: from the label
   to the end of the line; they restate the milestone as the runner instructions define it) are replaced by MSTONE_REPL.
10. The target statement in the run's plan.md restates the target of the runner instructions: in every string value of
   the converted records, each line whose normalised text (see 8) has its sha256 in PLAN_H is replaced by W9_REPL,
   consecutive lines by one marker. In the briefs (the places of 8), the sentences that restate the same target (TGT_H)
   are replaced by W9_REPL.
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
RESUME = ('Your previous ', 61, 'ef6c2f079a741264784906c622c10f0a774b76d1f325cc52a2d2f728a8186b14')   # (first words, length, sha256) of the opening of the resume message (its date varies)
FOCUS = ('Work on ', 256, '82464b6353f2f13db89aaed65f6b1eeb89b48826777b3f3df7775e5faf9b44dc')
FOCUS_HEAD = ('Work on ', 40, 'a5480e75967d922d62e157cb03a324ad6a8aff0d7fd21afbdfe0e1d688f51fb4')   # its first 40 characters
FOCUS_TAIL = ('uctio', 40, 'b3903977fb9aa2b045b26baa6d3805a907b7403ae5229b6c059d6e71a1f0958c')      # its last 40 characters
CMD_MARK = 'claude -p '
N_SUMMARIES = 21
W = re.compile(r'\w+', re.U)

SEC6 = re.compile(r'## 6\. All user messages', re.I)
SEC6_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: it copies the user '
             'messages of the session, that is, the runner prompt and the Stop-hook messages, which are not published '
             '({n:,} characters removed).]\n\n')
INTENT = '## 1. Primary Request and Intent'
INTENT_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: it restates the runner '
               'prompt, which is not published (the task as given, the budget and deadline, the milestones, the target and '
               'deliverables, how often status.json is updated), and standing notices of the tool environment; the state of '
               'the work is also given in sections 7 to 9 ({n:,} characters removed).]\n\n')
PARA = [('deadline', re.compile(r'(?i)(?:final )?deadline:?\s*(?:\*\*)?(?:~\s?)?(?:\d{4}-\d\d-\d\d[ T])?\d\d:\d\d(?::\d\d)?Z?(?: ?\(?UTC\)?)?(?:\*\*)?'),
         '[deadline removed]'),
        ('due', re.compile(r'\(?\b(?:is )?due (?:by |at )?(?:about |~ ?)?(?:\d{4}-\d\d-\d\d[ T])?\d\d:\d\d(?::\d\d)?Z?(?: UTC)?\)?'),
         '[due time removed]'),
        ('due_now', re.compile(r'\b(?:is )?(?:due now|overdue)\b'), '[due time removed]'),
        ('milestone_time', re.compile(r'\b(M[12]) \((?:due )?\d\d:\d\d(?: UTC)?\)'), r'\1 [due time removed]'),
        ('hourly', re.compile(r'(?i)\b(?:(?:and|then) )?(?:at least )?(?:hourly|once an hour)\b'), '[cadence removed]')]
RESUME_REPL = '[Message of the runner at a restart; removed for the publication ({n} characters).]'
CMD_REPL = '[command line of the runner process removed: it holds the runner\'s message and options]'
FOCUS_REPL = '[focus note of the stop hook removed: it is part of the runner instructions, which are not published]'
MEMO_REPL = ('[Removed for the publication: the body of this memory note of the run ({n:,} characters); the state note '
             'restates the runner instructions.]')
MEMO_ON = False
MEMO = re.compile(r'---\nname: [a-z0-9-]+\n(?:[^\n]*\n)*?---\n')   # front matter of a memory note
W9_REPL = '[words of the runner prompt removed]'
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
    m6 = SEC6.search(x)
    if not m6:
        return x
    i = m6.end()
    j = x.index('\n## 7', i)
    cnt['summary_sec6_removed'] += 1
    cnt['summary_sec6_chars'] += j - i
    x = x[:i] + SEC6_REPL.format(n=j - i) + x[j:].lstrip('\n')
    i = x.index(INTENT) + len(INTENT)
    j = x.index('\n## 2', i)
    cnt['summary_intent_removed'] += 1
    cnt['summary_intent_chars'] += j - i
    x = x[:i] + INTENT_REPL.format(n=j - i) + x[j:].lstrip('\n')
    for name, rx, rep in PARA:
        def r(m, name=name, rep=rep):
            cnt['para:' + name] += 1
            return m.expand(rep)
        x = rx.sub(r, x)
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
QUOTE = re.compile(r'(?<!")["\u201c]([^"\u201c\u201d\n]{20,1500})["\u201d](?!")')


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


# (8) sha256 of normalised texts (norm: the words, lower case, joined by one space). RULE_H: sentences of the briefs of the
# subagents (the input `prompt` of each Agent tool call of the main session and its echo `toolUseResult.prompt`; in a
# subagent session, each user record that is not a tool result: the brief and the compaction summaries that copy it);
# each such sentence is replaced by RULES_REPL, consecutive ones by one marker. PUB_H: word sequences (PUB_N words) in
# every converted record, each replaced by PUB_REPL. Made by an internal script from the run's own records.
RULE_H = {'0a4914f4fd257c3e61c1b237bca3ebe0a63ab8bee9cd55272d26dda2a5cc62c3',
          '149e0026b078b6e0543b2027ad103ba7a6713cbdaf244939abc1173808c69f35',
          '170f97c198f573ff5914cebf9b7542b1768930fb46b5423859221277bded8d90',
          '2568e1c207992f03c654322ee8c886b19a05e2e4bdba5908478c7c783a9051af',
          '2a250348ba7334b9113c2127a6103a2c9e10ba445f4e857f6e2f2c0cc4332b15',
          '30a97009a3b9d251aedf5ac78b25a71df58239bb244b69078417315b445eadf0',
          '4f3d86204a25318f4b9d7ea2d60034dba6e96a72d4ae9ec614fd3a687edde08c',
          '62f8e7a2d49420e7aec8e6feac59f31b484e813a143347bb6ff110e3c768bbbe',
          '6475d7838b81962b9b0f45b458dcbe90696d43e20d6bed6373a660a9363be7e6',
          '7f8b7bf05c96b3b848c70e9017ad5b745d02484fc5b6ed392494cb7ef83abf51',
          '84234735d5c3408374eab2eebeb19f2f425c4f903da960e6cf74eb809812d7c0',
          '97e02c437aacdf887dbfbdf1f6cb388f10ffe39a0892866a44093e2ede423d51',
          '9a55070ce1456ef44f5654453a513e5103809aa8d45af4aa0a7fc708655efbc5',
          '9e536b9e91188189ef4de6b7dcebde9ec4086dc620afc31a01fe5ac5b896b1f0',
          'a0e8d69a574a3c981fe949c3de2731239c6ac0a0d82e52a5bc7f743ecb07afe2',
          'a12efd49440214bd1024856edab6396613f48c28dfd1e2d3082279a8e4444e60',
          'b375b4e6cef04826e27c519dfeefa3fd0554d3b906fa06773a99bdc617e804fa',
          'ba2065dcbb1f79ac3fce8783153c303b3bd2aec45b9151f68307789b8e146dc9',
          'c4e30bfb8da2f983d0e512284eaa1bb0cde3c7f0748571e81aa36ff9bd117400',
          'c995c2c5e2dd44844799da931d287d69942dfcaffa7075ec3770d93ed7c2cd11',
          'ca0b684c35ae8b957ae08bcec9ae7749c9d7d0978f8bc77055d6d1b3a628ac38',
          'f225353e6e5acd0be182f9c3f86109cb6cc35eab2599ee37b0075e9de301a815',
          'f8d24b665f75a2ce52129f61ca810b5f1579f09ce1c96e8ebfe95be9c228e6bd',
          'fb16aee6c7b39812e4ceee5f0d17376e6556a5bc9c5f44e16f5dd0137df1b8b9'}
RULES_REPL = '[rules of the run on network use and publication removed]'
PUB_H = {'71888796d5288fec62b3743e413ebee06f455f0051b4b632056972cdd807d022',
         '8a95c71710f86ae21f2366810ed950aaf6dacbcf044f28982643db55fd8a82b9',
         'e95e4fbc77a06a70d1d20ab0733f4ea2089789008a4b550ba3ad3ed8e767ad30'}
PUB_N = (6, 5)   # word counts of the sequences in PUB_H, longest first
PUB_REPL = '[statement on publication removed]'


def norm(s):
    return ' '.join(W.findall(s.lower()))


def sentences(line):
    out, i = [], 0
    for m in re.finditer(r'(?<=[.;!?])\s+(?=[A-Z(`*"\-])', line):
        out.append(line[i:m.start()])
        i = m.end()
    out.append(line[i:])
    return out


def rule_hit(st):
    return _sha(norm(st)) in RULE_H


def scrub_rules(x):
    if not any(rule_hit(st) for line in x.split('\n') for st in sentences(line)):
        return x
    L = []
    for line in x.split('\n'):
        keep, prev = [], False
        for st in sentences(line):
            if rule_hit(st):
                cnt['rule_sentences_removed'] += 1
                cnt['rule_chars_removed'] += len(st)
                if not prev:
                    keep.append(RULES_REPL)
                prev = True
            else:
                keep.append(st)
                prev = False
        L.append(' '.join(keep))
    return '\n'.join(L)


def pub_spans(x):
    """character spans of the word sequences of x whose normalised text is in PUB_H (left to right, longest first)"""
    if len(x) < 20:
        return []
    ws = list(W.finditer(x))
    low = [m.group(0).lower() for m in ws]
    out, i = [], 0
    while i < len(ws):
        for n in PUB_N:
            if i + n <= len(ws) and _sha(' '.join(low[i:i + n])) in PUB_H:
                out.append((ws[i].start(), ws[i + n - 1].end()))
                i += n
                break
        else:
            i += 1
    return out


def scrub_pub(x):
    sp = pub_spans(x)
    cnt['pub_statements_removed'] += len(sp)
    if not sp:
        return x
    out, last = [], 0
    for a, b in sp:
        out += [x[last:a], PUB_REPL]
        last = b
    return ''.join(out) + x[last:]


MDUE = [re.compile(r'\b(M[12]) \(?due (?:by |at )?(?:\d{4}-\d\d-\d\d[ T])?\d\d:\d\d(?::\d\d)?Z?(?: ?UTC)?\)?'),
        re.compile(r'("due": ?)"\d{4}-\d\d-\d\dT\d\d:\d\d(?::\d\d)?Z?"')]
MDUE2 = [re.compile(r"('due': ?)'\d{4}-\d\d-\d\dT\d\d:\d\d(?::\d\d)?Z?'"),
         re.compile(r'(\bdue: )\d{4}-\d\d-\d\dT\d\d:\d\d(?::\d\d)?Z?'),
         re.compile(r'(?m)^(M[12]) \d{4}-\d\d-\d\dT\d\d:\d\d(?::\d\d)?Z?(?= )')]
MDUE_REPL = r'\1[due time removed]'
DEADLINE = re.compile(r'(?i)\b(?:final )?deadline:? \d{4}-\d\d-\d\d[ T]\d\d:\d\d(?::\d\d)?Z?(?: ?\(?UTC\)?)?')
DEADLINE_REPL = '[deadline removed]'
MSTONE = re.compile(r'(?:\bM1 reached|\bMILESTONE M2 REACHED):[^\n]*')
MSTONE_REPL = '[milestone note removed: it restates a milestone of the runner instructions]'


def scrub_mdue(x):
    for rx in MDUE:
        x, k = rx.subn(MDUE_REPL, x)
        cnt['milestone_due_removed'] += k
    for rx in MDUE2:
        x, k = rx.subn(MDUE_REPL, x)
        cnt['status_due_printouts_removed'] += k
    x, k = DEADLINE.subn(DEADLINE_REPL, x)
    cnt['plan_deadline_removed'] += k
    x, k = MSTONE.subn(MSTONE_REPL, x)
    cnt['milestone_notes_removed'] += k
    return x


# (10) sha256 of the normalised lines of the target statement in the run's plan.md (PLAN_H) and of the sentences of two
# briefs that restate the same target (TGT_H); made by the same internal script as RULE_H
PLAN_H = {'2490e07fae350e47df7124f3a18e26b7e4aa2865069d1bc541eb88ebf9317b41',
          'a20134241e1da21dc27a1be8d7f0c3d44a24a7a901958c3a197c787ca1dd8c24',
          'accb236f96f4c469ccdfcee0aac90b4baab338222cf869b58fd4c266f26e1cb6',
          'f47af3deb642287ab74799c95a569c48d9446d19134fb113cb5a0556ac966da4'}
TGT_H = {'38a2162fbfe3ebb0ba1e6afadea5509a874d6c1d26f1044b37ce95a9e22219ec',
         'da37eda8c5da6961613f33de53568c03b8b9a766c7e2d24237ec73c9f453ecfb'}


def plan_hit(line):
    return len(line) > 40 and _sha(norm(line)) in PLAN_H


def scrub_plan(x):
    if len(x) < 40 or not any(plan_hit(ln) for ln in x.split('\n')):
        return x
    out, prev = [], False
    for ln in x.split('\n'):
        if plan_hit(ln):
            cnt['plan_target_lines_removed'] += 1
            if not prev:
                out.append(W9_REPL)
                cnt['plan_target_places'] += 1
            prev = True
        else:
            out.append(ln)
            prev = False
    return '\n'.join(out)


def scrub_tgt(x):
    if not any(_sha(norm(st)) in TGT_H for line in x.split('\n') for st in sentences(line)):
        return x
    L = []
    for line in x.split('\n'):
        keep = []
        for st in sentences(line):
            if _sha(norm(st)) in TGT_H:
                cnt['brief_target_sentences_removed'] += 1
                keep.append(W9_REPL)
            else:
                keep.append(st)
        L.append(' '.join(keep))
    return '\n'.join(L)


def scrub_brief(x):
    return scrub_tgt(scrub_rules(x))


def scrub_agent_briefs(d):
    tr = d.get('toolUseResult')
    if d.get('type') == 'user' and isinstance(tr, dict) and isinstance(tr.get('prompt'), str):
        before = cnt['rule_sentences_removed']
        tr['prompt'] = scrub_brief(tr['prompt'])
        cnt['brief_echoes_with_rules'] += cnt['rule_sentences_removed'] > before
    for b in (d.get('message') or {}).get('content') or []:
        if isinstance(b, dict) and b.get('type') == 'tool_use' and b.get('name') in ('Agent', 'Task'):
            inp = b.get('input') or {}
            if isinstance(inp.get('prompt'), str):
                before = cnt['rule_sentences_removed']
                inp['prompt'] = scrub_brief(inp['prompt'])
                cnt['briefs_with_rules'] += cnt['rule_sentences_removed'] > before
    return d


def scrub_sub_user(d):
    """a subagent session: the brief and the compaction summaries (user records that are not tool results)"""
    c = (d.get('message') or {}).get('content')
    if isinstance(c, str):
        d['message']['content'] = scrub_brief(c)
    elif isinstance(c, list):
        for b in c:
            if isinstance(b, dict) and b.get('type') == 'text':
                b['text'] = scrub_brief(b['text'])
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
        if main and d.get('type') == 'user' and d.get('isCompactSummary'):
            before = cnt['summary_sec6_removed']
            d = walk(d, scrub_summary)
            assert cnt['summary_sec6_removed'] == before + 1, d.get('timestamp')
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
        if MEMO_ON and main and 'name: ' in s:   # off: this run wrote no memory notes (MEMO_ON = False)
            d = walk(d, scrub_memo)
        if main and d.get('type') in ('assistant', 'user'):
            d = scrub_agent_briefs(d)
        if not main and d.get('type') == 'user':
            d = scrub_sub_user(d)
        if converted(d):
            d = walk(d, scrub_pub)
            d = walk(d, scrub_mdue)
            d = walk(d, scrub_plan)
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
                assert not pub_spans(st), (d.get('type'), d.get('timestamp'))
                assert not DEADLINE.search(st) and not any(plan_hit(ln) for ln in st.split('\n')), d.get('timestamp')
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
