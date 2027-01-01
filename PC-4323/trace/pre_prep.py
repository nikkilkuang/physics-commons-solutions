#!/usr/bin/env python3
"""Prepare one redacted Claude Code session file of the PC-4323 v2 run before runner/pctrace_prep.py.

  python3 -I pre_prep.py <redacted.jsonl.gz> <out.jsonl.gz> <counts.json> --w9 <hashes.json> [--main]

Copied from the pre_prep.py of the PC-16219 package (which follows PC-13158, PC-4933, PC-3687, PC-4321 and PC-2878),
with the constants of this run (focus note, number of summaries, due times, the plan line of rule 11) and five new
rules: 12 (the section "Exact target" of the run's plan.md), 13 (sentences that name the partial aim set by the
runner), 14 (the times at which the run's status updates were due), 15 (quotations of the focus note of the stop hook
and phrases of the runner's instructions) and 16 (sentences of the summaries that restate a stage of work set by the
runner). No runner-prompt text is kept,
verbatim or restated. So that this file holds none of the wording of the runner's instructions, every passage is
recognised by its place, by a generic pattern, or by the length and sha256 of a piece of text, never by the text itself.

1. (--main) Drop the runner prompt: the first user message of the main session is the task prompt of the runner, which
   is not published. The user record whose content is a string beginning with its opening sentence (length PROMPT_LEN,
   sha256 PROMPT_SHA256) is dropped (asserted: exactly one).
2. Compaction summaries (main session: asserted N_SUMMARIES; subagent sessions: every summary they contain). (a) The body of section "## 6. All user messages" (in
   one summary "## 7."), up to the next section heading, copies the runner prompt and the Stop-hook messages: replaced by SEC6_REPL. (b) The body of section
   "## 1. Primary Request and Intent", up to the heading "## 2", restates the runner prompt (the task as given, the
   budget and deadline, the milestones and their due times, the target and the claim wording of the prompt, the cadence
   of status.json) and the standing notices of the tool environment: replaced by INTENT_REPL. The run's state is also in
   sections 7 to 9, which are kept. In a subagent session the two sections copy or restate the brief of the main agent,
   which is the first message of that record; they are replaced by SEC6_REPL_SUB and INTENT_REPL_SUB. (c) In the rest of each summary, the deadline of the run, due times and the status
   cadence of the prompt are replaced by short markers, and so are the restatements of the prompt's target in
   parentheses after the word "target" in the summary's phrase for the aim of the user (generic patterns PARA). (d) In the other converted records, every copy
   of one of these two sections (the agent once printed its own compaction summary from its session file) has its body,
   up to the next section heading of the copy, a line starting with '=====' (the agent's print separator), the next
   copy or the end of the string, replaced by COPY_REPL.
3. The runner's resume message (recognised by its length and sha256, RESUME) occurs nowhere (asserted; this run was not
   restarted).
4. The runner's process command line: some process listings (ps) show the runner's own process `claude -p <message>
   <runner options>`. In every string value of every record, each line that contains CMD_MARK is replaced by CMD_REPL,
   keeping a leading process id if there is one.
5. The focus note of the stop hook: the runner's stop hook appends a focus note, read from a file of the runner, to its
   "Time remaining" message. Every copy of the note (length and sha256, FOCUS) in every string value is replaced by
   FOCUS_REPL; afterwards neither its first nor its last 40 characters occur (asserted). The generic text of the hook
   messages (the time remaining and the general requests of the hook's template) is kept.
6. (--main) Memory notes: the run wrote memory notes (front matter "---\\nname: <note>\\n...---\\n"); the body of the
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
8. Restatements of the runner prompt in the main agent's briefs for its referees: the paragraph that starts with
   ASKED (the main agent's summary of the runner's task, in the brief files it wrote and the referees read) is replaced,
   from the end of ASKED to the next blank line, by ASKED_REPL; afterwards ASKED is followed by the marker only (asserted).
9. Rules of the session: every paragraph (text between blank lines) of a string value that contains at least NET_MIN of
   the nine names in NET_SITES, at least one of them in NET_RARE (a restatement of rules of the runner, in the briefs and
   summaries; a list of the run's literature searches does not contain these), is replaced by NET_REPL. If only some
   lines of such a paragraph (items of a list in a brief) meet this condition, only these lines are replaced, by
   NET_LINE_REPL after their list mark. The names are given as sha256 only; a name is one or two consecutive tokens
   (NET_TOKEN, trailing dots stripped, joined by a space).
10. Deadline and due times: in every string value of the records that are converted, except the record time stamps,
   the patterns PARA (deadline, due time, status cadence) and TIMES (the due-time values of the milestones in
   status.json; the deadline as a date and time) are replaced by short markers. The time-remaining line of the stop hook
   is generic and kept.
11. The plan's restatement of a part of the runner instructions: each piece of PIECES (first words, length and sha256 of one
   line of plan.md) is replaced by PIECE_REPL in every string value of the converted records.
12. The section "Exact target" of the run's plan.md restates the aim set by the runner: wherever the plan is written or
   shown (TARGET: the heading, also after a line number of cat -n, grep -n or the Read tool), the body of the section,
   up to the next heading line (also after such a line number) or the end of the string, is replaced by TARGET_REPL
   (asserted: at most TARGET_MAX characters each).
13. Sentences that name the partial aim that the runner's instructions set in case the full aim is not reached (the
   word for it, FB_WORD, is given as sha256 only): an occurrence of the word after one of the words FB_BEFORE (sha256),
   or at the start of a line (also after a diff sign or a tab) before " (" or ": ", and not inside a file or folder name
   and not before one of the words FB_KEEP (sha256; the run used the same word for a backup folder of a referee and for
   a backup value and bound) makes its sentence (within its line, from the last full stop, semicolon or colon followed
   by a space, or quotation mark, up to the next one) be replaced by FB_REPL, in every converted record.
14. Times at which the run's status updates or its stages of work were due (STATUS_DUE: "status.json by HH:MM",
   "status update due at HH:MM", "status.json (next by HH:MM", "next due by HH:MM", "was made at HH:MM (N min late)",
   "M1 (HH:MM UTC today)", "mark M2 ... before HH:MM", with digits) are replaced by short markers.
15. Quotations of the focus note of the stop hook, and phrases of the runner's instructions: every maximal run of words
   covered by 6-word windows of the focus note that do not occur in task.md (--w9 key sha256_focus6), every phrase of
   the focus note that the run quoted (number of words and sha256 of the lowercased words, key sha256_focusp), and every
   phrase of the instructions or of the run's paraphrase of one (key sha256_rules) is replaced by FQ_REPL or RULE_REPL,
   in every converted record.
16. In the compaction summaries, each sentence that names a stage of work set by the runner by its id (MS_RX: the id
   in bold before " (", or after "for", "go for", "mark") restates that stage: it is replaced by MS_REPL.
Rules 2 (d), 11, 12, 13, 8, 9, 7, 15, 14 and 10 are applied in this order to the records that are converted.
Afterwards (asserted on every record of type user, assistant, system or attachment): neither the opening sentence of
the runner prompt, nor its resume message, nor the focus note or its first or last 40 characters, nor the command-line
mark occurs. The other internal records are not converted (trace_filter.py drops them). Every other record is copied
unchanged (re-serialized as JSON).
"""
import gzip, hashlib, json, re, sys
from collections import Counter

PROMPT_LEN = 73   # the opening sentence of the runner prompt: its length and sha256 (UTF-8); same sentence as in PC-16219
PROMPT_SHA256 = 'e208916b5324dae28a066c0ec45dee5379f1fe9aa46e273fc40ca67d34ab8b48'
PROMPT_WORDS = 'You are '   # its first two words, where the search starts
RESUME = ('Your previous ', 269, '6c66b52bce7e264d44d63dc7d55255d0fb8c0d91d3186f6ec0463a4d87eb924f')   # (first words, length, sha256)
FOCUS = ('Work on ', 226, '164fb48b574f04b07ac5031697df44af415566a7543d15ad68f33358a3207cea')
FOCUS_HEAD = ('Work on ', 40, 'a5480e75967d922d62e157cb03a324ad6a8aff0d7fd21afbdfe0e1d688f51fb4')   # its first 40 characters
FOCUS_TAIL = ('uctio', 40, 'b3903977fb9aa2b045b26baa6d3805a907b7403ae5229b6c059d6e71a1f0958c')      # its last 40 characters
CMD_MARK = 'claude -p '
N_SUMMARIES = 54
W = re.compile(r'\w+', re.U)

# section headings of the summaries: "## 6. All user messages" (main session), "6. All user messages:" or
# "6. **All user messages**" (some subagent sessions)
SEC6 = re.compile(r'^(?:## )?\d+\. (?:\*\*)?All user messages(?:\*\*)?:?', re.M)
INTENT_RX = re.compile(r'^(?:## )?1\. (?:\*\*)?Primary Request and Intent(?:\*\*)?:?', re.M)
NEXT_SEC = re.compile(r'\n(?:## \d+\. |\d+\. (?:\*\*)?(?:Key Technical Concepts|Files and Code|Errors and fixes|Problem Solving|'
                      r'All user messages|Pending Tasks|Current Work|Optional Next Step))')
SEC6_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: it copies the user '
             'messages of the session, that is, the runner prompt and the Stop-hook messages, which are not published '
             '({n:,} characters removed).]\n\n')
INTENT_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: it restates the runner '
               'prompt, which is not published (the task as given, the budget and deadline, the milestones, the target and '
               'deliverables, how often status.json is updated), and standing notices of the tool environment; the state of '
               'the work is also given in sections 7 to 9 ({n:,} characters removed).]\n\n')
PARA = [('deadline', re.compile(r'[Dd]eadline:?\s*(?:\*\*)?(?:\d{4}-\d\d-\d\d[ T]|\d\d? [A-Z][a-z]{2} )?\d\d:\d\d(?::\d\d)?Z?(?: ?\(?UTC\)?)?(?:\*\*)?'),
         '[deadline removed]'),
        ('due', re.compile(r'\(?\bdue (?:by |at |before )?(?:about |~)?(?:\d{4}-\d\d-\d\d[ T])?\d\d:\d\d(?::\d\d)?Z?(?: UTC)?\)?'),
         '[due time removed]'),
        ('hourly', re.compile(r'\b(?:(?:and|then) )?(?:at least )?hourly\b', re.I), '[cadence removed]'),
        ('target', re.compile(r"(?<=user's \w{4} target) \([^()\n]{10,600}\)"), ' [restatement of the runner prompt removed]')]
TIMES = [('due_value', re.compile(r"""(\\?["']due\\?["']\s*:\s*)\\?["']\d{4}-\d\d-\d\dT\d\d:\d\d(?::\d\d)?Z?\\?["']"""),
          lambda m: m.group(1) + '"[due time removed]"'),
         ('due_iso', re.compile(r'\b\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ'),
          lambda m: '[due time removed]' if _sha(m.group(0)) in DUE_ISO else m.group(0)),
         ('deadline_time', re.compile(r'\b(\d{4}-\d\d-\d\d)[ T](\d\d:\d\d)(?::00)?(?![:\d])Z?(?: ?\(?UTC\)?)?'),
          lambda m: '[deadline removed]' if _sha(m.group(1) + ' ' + m.group(2)) in DEADLINE else m.group(0))]
# the due times of the runner's milestones as written in status.json, and the deadline (date and hour:minute): sha256 only
DUE_ISO = {'1fcbdb0c284a3f653d9fe28ad93198379128fffb5f60b5806587127beed2bcd3',
           '2f0f9c6483124a7d9b5604d499381a5f1b9571f5959900dc045f5b64db4197b1'}
DEADLINE = {'5b7b49469ad8ad7cf5b5720f4dacaa7e2fa38d21675d072f5e9f9fa6c7869c59'}
COPY_REPL = ('\n\n[The body of this section of a copy of a compaction summary is removed for the publication, as in the '
             'summaries themselves ({n:,} characters removed).]\n')
COPY_END = re.compile(r'\n## \d+\. |\n=====')
PIECES = [('T1 for ', 49, 'fe128b70f45a070b257da0e0c30a0f45cec0eebd55042ac54b1f1c125caf309e')]   # a line of plan.md, after its first word
PIECE_REPL = '[restatement of a part of the runner instructions removed]'
# (12) the section "Exact target" of plan.md
TGT_HEAD = re.compile(r'#+ *Exact target\b[^\n\\]*')
LINE_SEP = re.compile(r'\n|\\n')
HEADLINE = re.compile(r'[ \t]*(?:\d+[-:\t\u2192][ \t]*)?#')   # a heading line, also after a line number
TARGET_MAX = 1500
TARGET_REPL = ("[Removed for the publication: the body of this section of plan.md, the run's restatement of the aim set by "
               "its instructions; the question itself is in task.md.]")
# (13) the partial aim set by the runner: the word (sha256), the words before it that make it the runner's ("the", "its"), and the
# words after it that make it the run's own backup (a folder, a run, a value, a bound); sha256 only
FB_WORD = {'5c7ee2074b65853f71fc5a01ce194ff26deedf6daacdb715c6beefdfd3f31b35'}
FB_BEFORE = {'b9776d7ddf459c9ad5b0e1d6ac61e27befb5e99fd62446677600d7cacef544d0', 'ea103d6cb5c3fb3d696cdc37a84bf62cd929fc5bf47e9c7250bab7d5f8d45e97'}
FB_KEEP = {'acba25512100f80b56fc3ccd14c65be55d94800cda77585c5f41a887e398f9be', 'cd42404d52ad55ccfa9aca4adc828aa5800ad9d385a0671fbcbf724118320619', '5e1cf42878df58fea7bfa45b715b7832d889092ad23e802e63912b1bfd205630'}
FB_TOKEN = re.compile(r'\b\w{8}\b')
FB_END = re.compile(r'[.;:](?=\s|\\n|$)|\n|\\n|"|$')
FB_START = re.compile(r'(?:[.;:]\s+|\n|\\n|"|^)(?=[^.;:\n"]*$)')
FB_REPL = "[words removed for the publication: they restate a part of the runner's instructions]"
FQ_REPL = '[words of the focus note of the stop hook removed]'
RULE_REPL = "[words removed for the publication: they restate a part of the runner's instructions]"
# (16) sentences of the compaction summaries that restate a stage of work set by the runner (named by its id)
MS_RX = re.compile(r'\*\*M[12] \(|\b(?:go for|for|[Mm]ark|[Mm]arks|[Mm]arking) M[12]\b')
MS_START = re.compile(r'(?:\.\s|\n|^)(?=[^\n]*$)')
MS_END = re.compile(r'\.(?=\s)|\n|$')
MS_REPL = "[words removed for the publication: they restate a stage of work set by the runner's instructions]"
# (14) times at which the run's status updates were due (generic patterns, no times)
STATUS_DUE = [re.compile(r'(status(?:\.json)?(?: update)?) (\(?)(?:next )?(?:by|due(?: at)?|before) (?:about |~)?\d\d:\d\d(?: UTC)?'),
              re.compile(r'(?<=was made at )\d\d:\d\d \(\d+ min late\)'),
              re.compile(r'\bnext due by (?:\*\*)?\d\d:\d\d(?: UTC)?(?:\*\*)?'),
              re.compile(r'(?<=\bM[12] \()\d\d:\d\d(?: UTC)?(?: today)?(?=\))'),
              re.compile(r'(\b[Mm]ark M[12]\b[^.\n]{0,30}? before )\d\d:\d\d(?: UTC)?')]
STATUS_DUE_REPL = ['\\1 \\2[due time removed]', '[time removed]', 'next [due time removed]', '[due time removed]',
                   '\\1[due time removed]']
RESUME_REPL = '[Message of the runner at a restart; removed for the publication ({n} characters).]'
CMD_REPL = '[command line of the runner process removed: it holds the runner\'s message and options]'
FOCUS_REPL = '[focus note of the stop hook removed: it is part of the runner instructions, which are not published]'
MEMO_REPL = ('[Removed for the publication: the body of this memory note of the run ({n:,} characters); the state note '
             'restates the runner instructions.]')
MEMO = re.compile(r'---\nname: [a-z0-9-]+\n(?:[^\n]*\n)*?---\n')   # front matter of a memory note
W9_REPL = '[words of the runner prompt removed]'
SEC6_REPL_SUB = ('\n\n[The body of this section of the compaction summary is removed for the publication: it copies the user '
                 'messages of this subagent session, that is, the brief of the main agent, which is the first message of this '
                 'record ({n:,} characters removed).]\n\n')
INTENT_REPL_SUB = ('\n\n[The body of this section of the compaction summary is removed for the publication: it restates the brief '
                   'of the main agent, which is the first message of this record ({n:,} characters removed).]\n\n')
ASKED = '**What was asked (from the user, shortened).**'
ASKED_REPL = (' [The main agent\'s summary of the task given by the runner is removed for the publication: it restates the '
              'runner prompt, which is not published.]')
NET_SITES = {
    '2d546634e2a591d09e96b285c4d4ccdef0f0a3c41909c778b20a85dc23e24366',
    '1fa917349a4524fed4d665c68e977618f7b6e97b83c9330aae4a546024a80c08',
    'e0da427360932477c85cb6483b3b07fec49056eef818073983a1a0260e68d2fe',
    'ed769f3337335f1c7770367ea46a8baec62be1ecf5468bd3258044486b8cb703',
    'c99fa6738e0b7b99bab3d22338313680841a377369985e4e06c1703712c11b76',
    'd38b38a2dd476e045c299e8ee5d6466834456d97bd592a71746b423a6a05f386',
    '3c6726d5f72f8603806aaf2fd41aded0ace5bbd887ebee8a1397f01728e20c56',
    '168bdaf701b2d9cba8f3ba72450cc337c4a864b602b181eddd26ad29e5cd2b88',
    'f911e414cf6bdfc595532ab166b5ba0f63d73c021452fcdacbda363dda6ad8fb',
}
NET_MIN = 5
NET_RARE = {
    'ed769f3337335f1c7770367ea46a8baec62be1ecf5468bd3258044486b8cb703',
    'd38b38a2dd476e045c299e8ee5d6466834456d97bd592a71746b423a6a05f386',
    '3c6726d5f72f8603806aaf2fd41aded0ace5bbd887ebee8a1397f01728e20c56',
}
NET_TOKEN = re.compile(r'[\w.]+')
NET_REPL = '[Paragraph removed for the publication: it restates rules of the runner for the session, which are not published.]'
NET_LINE_REPL = '[Words removed for the publication: they restate rules of the runner for the session, which are not published.]'
LIST_HEAD = re.compile(r'[ \t]*(?:[-*]|\d+[.)])[ \t]+')
PARA_SPLIT = re.compile(r'(\n[ \t]*\n)')
LINE = re.compile(r'^(\s*\d+\s+)?(.*?)' + re.escape(CMD_MARK) + r'[^\n]*', re.M)

src, dst, cnt_path = sys.argv[1:4]
main = '--main' in sys.argv
WIN = json.load(open(sys.argv[sys.argv.index('--w9') + 1]))
W9 = set(WIN['sha256'])
W6 = set(WIN['sha256_w6'])
WF6 = set(WIN['sha256_focus6'])
WR = set(WIN['sha256_rules'])
RULE_K = sorted(set(WIN['rules_k']))
WFP = set(WIN['sha256_focusp'])
FOCUSP_K = sorted(set(WIN['focusp_k']))
cnt = Counter()
changed_cmd, focus_records, w9_records, NETLOG = [], [], [], []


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


def scrub_summary(x, sub=False):
    m = SEC6.search(x)
    if not m:
        return x
    i = m.end()
    j = NEXT_SEC.search(x, i).start()
    cnt['summary_sec6_removed'] += 1
    cnt['summary_sec6_chars'] += j - i
    x = x[:i] + (SEC6_REPL_SUB if sub else SEC6_REPL).format(n=j - i) + x[j:].lstrip('\n')
    i = INTENT_RX.search(x).end()
    j = NEXT_SEC.search(x, i).start()
    cnt['summary_intent_removed'] += 1
    cnt['summary_intent_chars'] += j - i
    x = x[:i] + (INTENT_REPL_SUB if sub else INTENT_REPL).format(n=j - i) + x[j:].lstrip('\n')
    for name, rx, rep in PARA:
        def r(m, name=name, rep=rep):
            cnt['para:' + name] += 1
            return rep
        x = rx.sub(r, x)
    return scrub_stages(x)


def scrub_stages(x):
    """(16) in a compaction summary, each sentence (within its line, from the last full stop followed by a space or the
    start of the line, up to the next full stop followed by a space, or the end of the line) that names a stage of work of
    the runner by its id (MS_RX) is replaced by MS_REPL"""
    out, last = [], 0
    for m in MS_RX.finditer(x):
        if m.start() < last:
            continue
        a = [s.end() for s in MS_START.finditer(x[:m.start()])][-1]
        b = MS_END.search(x, m.end()).end()
        out += [x[last:a], MS_REPL + ('.' if x[b - 1:b] == '.' else '') + ('\n' if x[b - 1:b] == '\n' else '')]
        cnt['milestone_sentences_removed'] += 1
        cnt['milestone_chars_removed'] += b - a
        last = b
    return ''.join(out) + x[last:]


def scrub_copies(x):
    """(2 d) copies of the sections "Primary Request and Intent" and "All user messages" outside the summary records"""
    if not INTENT_RX.search(x) and not SEC6.search(x):
        return x
    heads = sorted([(m.start(), m.end()) for m in INTENT_RX.finditer(x)] +
                   [(m.start(), m.end()) for m in SEC6.finditer(x)])
    out, last = [], 0
    for k, (h0, a) in enumerate(heads):
        m = COPY_END.search(x, a)
        b = m.start() if m else len(x)
        if k + 1 < len(heads):
            b = min(b, heads[k + 1][0])
        out += [x[last:a], COPY_REPL.format(n=b - a)]
        cnt['summary_copy_sections_removed'] += 1
        cnt['summary_copy_chars_removed'] += b - a
        last = b
    return ''.join(out) + x[last:]


def scrub_times(x):
    """(10) deadline, due times and the status cadence"""
    for name, rx, r_ in PARA[:3] + TIMES:
        def f(m, name=name, r_=r_):
            y = r_(m) if callable(r_) else r_
            if y != m.group(0):
                cnt['time:' + name] += 1
            return y
        x = rx.sub(f, x)
    return x


def scrub_target(x):
    """(12) the body of the section "Exact target" of plan.md, up to the next heading line or the end of the string"""
    if 'Exact target' not in x:
        return x
    out, last = [], 0
    for m in TGT_HEAD.finditer(x):
        if m.start() < last:
            continue
        a, b = m.end(), len(x)
        seps = list(LINE_SEP.finditer(x, a))
        for sp in seps:
            if HEADLINE.match(x, sp.end()):
                b = sp.start()
                break
        if b <= a or not x[a:b].strip(' \t\n\\n'):
            continue
        assert b - a <= TARGET_MAX, (b - a, x[a:a + 80])
        sep = seps[0].group(0) if seps and seps[0].start() == a else ''
        out += [x[last:a], sep + TARGET_REPL]
        cnt['target_sections_removed'] += 1
        cnt['target_chars_removed'] += b - a
        last = b
    return ''.join(out) + x[last:]


def scrub_partial_aim(x):
    """(13) sentences that name the partial aim set by the runner"""
    if 'back' not in x.lower():
        return x
    spans = []
    for m in FB_TOKEN.finditer(x):
        if _sha(m.group(0).lower()) not in FB_WORD:
            continue
        a, b = m.start(), m.end()
        if x[a - 1:a] in ('/', '_') or x[b:b + 1] in ('/', '_'):
            continue
        pw = re.search(r'(\w+)[^\w\n]*$', x[max(0, a - 40):a])
        nw = re.match(r'[^\w\n]*(\w+)', x[b:b + 40])
        if nw and _sha(nw.group(1).lower()) in FB_KEEP:
            continue
        line_start = a == 0 or x[a - 1] in '\n-+\t' or x[max(0, a - 2):a] == '\\n' or \
            bool(re.search(r'(?:^|\n)\d+[:-]$', x[max(0, a - 8):a]))   # also after a line number of grep -n
        if not ((pw and _sha(pw.group(1).lower()) in FB_BEFORE) or (line_start and x[b:b + 2] in (' (', ': '))):
            continue
        s0 = FB_START.search(x[max(0, a - 600):a])
        s0 = max(0, a - 600) + s0.end() if s0 else a
        e = FB_END.search(x, b)
        e = e.start() if e else len(x)
        spans.append((s0, e))
    if not spans:
        return x
    out, last = [], 0
    for s0, e in spans:
        if s0 < last:
            continue
        out += [x[last:s0], FB_REPL]
        cnt['partial_aim_sentences_removed'] += 1
        cnt['partial_aim_chars_removed'] += e - s0
        last = e
    return ''.join(out) + x[last:]


def scrub_focus_quotes(x):
    """(15) runs of words covered by 6-word windows of the focus note, phrases of the focus note, and phrases of the
    runner's instructions"""
    if len(x) < 20:
        return x
    sp = windows(x, 6, WF6)
    for k in RULE_K:
        sp += [(a, b, -k) for a, b, _ in windows(x, k, WR)]
    for k in FOCUSP_K:
        sp += [(a, b, k) for a, b, _ in windows(x, k, WFP)]
    if not sp:
        return x
    sp.sort()
    out, last = [], 0
    for a, b, k in sp:
        if a < last:
            continue
        out += [x[last:a], RULE_REPL if k < 0 else FQ_REPL]
        cnt['rule_phrases_removed' if k < 0 else 'focus_quotes_removed'] += 1
        last = b
    return ''.join(out) + x[last:]


def scrub_status_due(x):
    """(14) times at which the run's status updates were due"""
    for rx, r_ in zip(STATUS_DUE, STATUS_DUE_REPL):
        x, k = rx.subn(r_, x)
        cnt['status_due_removed'] += k
    return x


def scrub_pieces(x):
    """(11) the first plan's restatement of a part of the runner instructions"""
    for pc in PIECES:
        pos = find_all(x, pc)
        if pos:
            out, last = [], 0
            for i in pos:
                out += [x[last:i], PIECE_REPL]
                last = i + pc[1]
            cnt['pieces_removed'] += len(pos)
            x = ''.join(out) + x[last:]
    return x


def walk_nt(x, f):
    """walk(), but the record time stamps (key 'timestamp') are not changed"""
    if isinstance(x, dict):
        return {k: (v if k == 'timestamp' else walk_nt(v, f)) for k, v in x.items()}
    if isinstance(x, list):
        return [walk_nt(v, f) for v in x]
    return walk(x, f)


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


def scrub_asked(x):
    """(8) the paragraph after ASKED, up to the next blank line"""
    if ASKED not in x:
        return x
    out, last = [], 0
    i = x.find(ASKED)
    while i >= 0:
        a = i + len(ASKED)
        b = x.find('\n\n', a)
        b = len(x) if b < 0 else b
        out += [x[last:a], ASKED_REPL]
        cnt['asked_removed'] += 1
        cnt['asked_chars_removed'] += b - a
        last = b
        i = x.find(ASKED, b)
    return ''.join(out) + x[last:]


def is_net(q):
    tok = [w.rstrip('.') for w in NET_TOKEN.findall(q)]
    names = {hashlib.sha256(w.encode()).hexdigest() for w in tok}
    names |= {hashlib.sha256(f'{a} {b}'.encode()).hexdigest() for a, b in zip(tok, tok[1:])}
    return len(names & NET_SITES) >= NET_MIN and bool(names & NET_RARE)


def scrub_net(x):
    """(9) paragraphs that contain at least NET_MIN of the names of NET_SITES, one of them in NET_RARE"""
    if len(x) < 60 or not is_net(x):
        return x
    parts = PARA_SPLIT.split(x)
    k = 0
    for n in range(0, len(parts), 2):
        if is_net(parts[n]):
            NETLOG.append(parts[n][:300])
            lines = parts[n].split('\n')
            bad = [is_net(q) for q in lines]
            if len(lines) > 1 and any(bad) and not all(bad):
                # a list or block with one or more lines that restate the rules: only these lines are replaced
                new = [(LIST_HEAD.match(q).group(0) if LIST_HEAD.match(q) else '') + NET_LINE_REPL if b else q
                       for q, b in zip(lines, bad)]
                y = '\n'.join(new)
                if not is_net(y):
                    cnt['net_chars_removed'] += sum(len(q) for q, b in zip(lines, bad) if b)
                    cnt['net_lines_removed'] += sum(bad)
                    parts[n] = y
                    k += 1
                    continue
            cnt['net_chars_removed'] += len(parts[n])
            parts[n] = NET_REPL
            k += 1
    cnt['net_paragraphs_removed'] += k
    return ''.join(parts)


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
            d = walk(d, lambda x: scrub_summary(x, sub=not main))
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
        if main and 'name: ' in s:
            d = walk(d, scrub_memo)
        if converted(d):
            before = cnt['w9_runs_removed'] + cnt['quote6_removed']
            if not d.get('isCompactSummary'):
                d = walk(d, scrub_copies)
            d = walk(d, scrub_pieces)
            d = walk(d, scrub_target)
            d = walk(d, scrub_partial_aim)
            d = walk(d, scrub_asked)
            d = walk(d, scrub_net)
            d = walk(d, scrub_quotes)
            d = walk(d, scrub_w9)
            d = walk(d, scrub_focus_quotes)
            d = walk(d, scrub_status_due)
            d = walk_nt(d, scrub_times)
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
                assert st.count(ASKED) == st.count(ASKED + ASKED_REPL), d.get('timestamp')
                assert not any(is_net(q) for q in PARA_SPLIT.split(st)[::2]), d.get('timestamp')
                assert not any(find_all(st, pc) for pc in PIECES), d.get('timestamp')
                assert d.get('isCompactSummary') or \
                    len(INTENT_RX.findall(st)) == len(re.findall(INTENT_RX.pattern + re.escape(COPY_REPL[:40]), st, re.M)), d.get('timestamp')
if main:
    assert cnt['runner_prompt_dropped'] == 1, dict(cnt)
    assert cnt['summaries'] == N_SUMMARIES and cnt['summary_sec6_removed'] == N_SUMMARIES \
        and cnt['summary_intent_removed'] == N_SUMMARIES, dict(cnt)
res = dict(cnt)
res['cmdline_records'] = changed_cmd
res['focus_user_messages'] = focus_records
res['w9_records'] = w9_records
res['net_paragraphs_first_300_chars'] = NETLOG
json.dump(res, open(cnt_path, 'w'), indent=1)
print(json.dumps({k: v for k, v in res.items() if k not in ('w9_records', 'cmdline_records', 'net_paragraphs_first_300_chars')}))
