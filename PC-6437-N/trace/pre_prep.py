#!/usr/bin/env python3
r"""Prepare one redacted Claude Code session file of the PC-6437 runs before runner/pctrace_prep.py.

  python3 -I pre_prep.py <redacted.jsonl.gz> <out.jsonl.gz> <counts.json> --record prior|followup --w9 <hashes.json>
          --rules <hashes.json> [--main]

Two records: `prior`, the first run (to its stop), and `followup`, the follow-up run, which was given the first run's
folder and a note that came with its runner prompt. The first package on PC-6437 (Theorems 2 and 3) used both, with a
cut of the follow-up run, the second (Theorems P and Q) `followup` with a later cut; this package uses `followup`, the
whole follow-up run. No text of the runner instructions (the two runner prompts, their templates, the focus notes and
the messages of the stop hook, the note given to the follow-up run with its prompt) is kept, verbatim or restated. So
that this file holds none of that wording, every passage is recognised by its place, by a generic pattern, or by the
length and sha256 of a piece of text (or the sha256 of its normalised words), never by the text itself. Adapted from the
pre_prep.py of the earlier PC-6437 package (steps 1-6, first run) and from the PC-16147 and PC-7363 packages (steps
7-11). In every converted record the steps are applied in the order 7, 10, 8, 9 (so that a marker of step 9 does not
split a quotation or a window of step 8).

1. (--main) Drop the runner prompt: the first user message of each main session is the task prompt of the runner, which
   is not published.
   Both prompts begin with the same opening sentence, recognised by its length PROMPT_LEN and sha256 PROMPT_SHA256. The
   user record whose content is a string beginning with it is dropped (asserted: exactly one).
2. (--main, prior) Replace the message of the runner that resumed the run after an infrastructure error (an API call
   failed) (recognised by its first words, length and sha256, RESUME): the user record is kept,
   with RESUME_REPL as its text (asserted: exactly one). Copies of it in other string values are replaced by
   RESUME_COPY_REPL. (followup: asserted absent.)
3. (--main) Compaction summaries (asserted: N_SUMMARIES[record]). In each, the body of section "## 1. Primary Request and
   Intent" (up to "## 2."; it restates the runner prompt: the task as given, the budget and deadline, the target and the
   fallback, the milestones with their due times, the rules, the deliverables, the Stop-hook message, together with the
   public problem statement and instructions of the environment), of section "## 6. All user messages" (up to "## 7"; it
   lists and quotes the runner's messages) and of section "## 7. Pending Tasks" (up to "## 8"; its lists mix the next
   steps with restatements of the rules and milestones of the prompt) is replaced by a marker. The rest of each summary
   (the run's own account of its work, its claim and its state) is kept, except for the passages of steps 5 and 7-11.
4. (--main) Tool outputs that print runner instructions: (prior) two outputs in which the agent printed parts of its own
   session file (SELF_IDS); (followup) the output of the command with which the run read the note that came with its
   runner prompt (COORD_IDS).
   Every string value of these tool results (message content and the echo toolUseResult) is replaced by a marker
   (asserted: the expected number of records).
5a. (followup) The messages of the stop hook: every passage "Time remaining: <h> h <m> min. " followed by one of the
   two messages of the stop hook (HOOK: first words, length, sha256; the first contains the focus note) is replaced by
   HOOK_REPL; a time remaining alone by LEFT_REPL. Afterwards no such passage is left (asserted).
5. Remove the focus note of the stop hook. (prior) In every string value, each passage that runs from the opening words of
   the note (HEAD_LEN characters) to its closing sentence (TAIL_LEN characters), at most MAX_SPAN characters long, is
   replaced by FOCUS_REPL; so is each quotation of the opening words followed by an ellipsis, and each occurrence of the
   closing sentence alone. (followup) Every copy of its note (FOCUS2: first words, length, sha256) is replaced by
   FOCUS_REPL. Afterwards neither the first nor the last 40 characters of a note occur (asserted).
6. (prior) Six pieces of the first prompt's wording (PHRASES, recognised by first word, length and sha256; counts
   asserted). In every user, assistant, system or attachment record: the arguments of the LaTeX address macros of third-party papers (\address, \curraddr, \email,
   \affil, ..., and \thanks, \footnote, \center if they hold an e-mail address; ends of addresses cut off in an output) by
   ADDR_REPL.
7. Rule sentences: in every string value of the converted records (the referee briefs, their echoes, the files and the
   compaction summaries that copy them), every sentence whose normalised words have their sha256 in the list
   'rule_sentences' of --rules (sentences that restate the runner's rules on publication and network use; made by
   make_rules.py, internal) is replaced by RULES_REPL, consecutive ones by one marker; every sentence in the list
   'milestone_sentences' (a sentence that lists what a milestone of the runner instructions consists of) by MS_REPL.
8. Remaining words of the runner's instructions: in every string value of the converted records (user, assistant, system,
   and attachments of type queued_command), (a) every double-quoted passage on one line (at most 1500 characters) that
   contains a 6-word window of the instruction files is replaced by W9_REPL inside the quotation marks, and (b) every
   maximal run of words covered by 9-word windows of them is replaced by W9_REPL (widened to the enclosing quotation).
   The windows are given as sha256 only (--w9, made by make_w9.py, internal). Windows that occur in the public task.md
   files, in the titles and the maintainers' note quoted in the submission, and in the first run's own texts (which the
   follow-up run's instructions quote) are not in these lists. Afterwards no such
   9-word window is left in these records (asserted).
9. Due times, deadlines and other timing rules of the runner instructions (every converted record): (a) generic
   patterns, case-insensitive: a deadline or a due time followed by a clock time, the label of an intermediate step
   followed by a clock time, a clock time after the word "refresh" (a planned refresh), the clock time of the next
   (status) update, an amount of time left, and the "due" fields of status.json (also as printed by Python) are
   replaced by short markers;
   (b) phrases and clauses that restate other timing rules or a due time without a clock time, recognised by the sha256
   of their first word, of their first two words and of the whole phrase (list 'timing' of --rules), are replaced by
   TIMING_REPL of their kind (a phrase that holds an opening parenthesis or backquote but not the closing one is widened
   by the closing one if it follows; a clause of the kind log_clause is removed with the punctuation before it; of a phrase of the
   kind due_last only the last word is replaced; a phrase whose last word is "due" is skipped if "to" follows or
   if that word begins a marker);
   (c) passages where the run restates what a milestone of the runner instructions consists of, recognised in the same
   way (list 'milestone' of --rules), are replaced by MS_REPL (kind ms_marker) or deleted (kind ms_drop, in the copies of
   two lines of the run's log.md, as in the log.md of the submission: with the parentheses around the passage and the
   space before them, or else with the space after it).
   (d) (NOTE, after (b) and (c)) references to the remaining time, the time left or the deadline of the run, a clock
   time after "until", "till", "before", "by", "at the latest", "time box", "time limit:" or "budget ends" (the bounds of
   its time boxes and plans), the durations of its time boxes, plans and of the referees' time limits (after "limit",
   "time box", "work at most", "finish within", "you have", "write ... after" and in the fallback of the plan, or as
   "N-minute budget" or "about N min from <clock time>"), a status update said to be due, and a status cadence are
   replaced by TIME_NOTE. Run times of scripts and commands are kept.
10. (followup) Lines of the run's plan.md and status.json (as written and as printed) that restate the target, the
   fallback or a rule of the runner instructions: every line or sentence whose normalised words have their sha256 in
   PLAN_H or in the list 'plan_lines' of --rules is replaced by W9_REPL, consecutive ones by one marker.
11. The runner's process command line (`claude -p ...`) in process listings: every such line is replaced by CMD_REPL.
Afterwards (asserted on every record of type user, assistant, system or attachment): neither the opening sentence of the
runner prompt, nor the resume message, nor a piece of a focus note, nor one of the PHRASES, nor the command-line mark
occurs; in converted records no 9-word window of step 8, no sentence or line of steps 7 and 10, no phrase of steps 9b
and 9c, and no word pair of the list 'milestone_absent' of --rules.
Every other record is copied unchanged (re-serialized as JSON).
"""
import gzip, hashlib, json, re, sys
from collections import Counter

PROMPT_LEN = 73   # the opening sentence of both runner prompts: its length and sha256 (UTF-8)
PROMPT_SHA256 = 'e208916b5324dae28a066c0ec45dee5379f1fe9aa46e273fc40ca67d34ab8b48'
PROMPT_WORDS = 'You are '   # its first two words, where the search for it starts
RESUME = ('Your ', 269, '8756da728fe3ea420edc4ab6f25b0b14850314c65c83edfdf837765c045ca851')   # (first word, length, sha256)
HEAD_LEN = 53   # the focus note of the first run: length and sha256 (UTF-8) of its opening words and of its closing sentence
HEAD_SHA256 = 'cc7c3eea2181dd38f09d3514b920dc7fc5124176710293e4647bb111e79a20c4'
TAIL_LEN = 81
TAIL_SHA256 = 'cf6f629552e45457ecdd865893b489fd4077f599f8e6be6987855d87e2c31a52'
FOCUS_LEN = 209   # the complete note
MAX_SPAN = 230
FOCUS_WORDS, TAIL_WORDS = 'Work on ', 'If a '   # the first two words of the note and of its closing sentence
FOCUS2 = ('Work on ', 365, '43785d0369ac2d5872bb476a565339dc0281bee7bbe7cf55b4a35ef4824b5937')   # the follow-up run's note
FOCUS2_HEAD = ('Work on ', 40, 'a5480e75967d922d62e157cb03a324ad6a8aff0d7fd21afbdfe0e1d688f51fb4')   # its first 40 characters
FOCUS2_TAIL = ('uctio', 40, 'b3903977fb9aa2b045b26baa6d3805a907b7403ae5229b6c059d6e71a1f0958c')      # its last 40 characters
SELF_IDS = {'toolu_bdrk_01MQngXndbbLVaLN2ukoAqHJ', 'toolu_bdrk_011hCS7PFeVBJkqnicXEyCZt'}
COORD_IDS = {'toolu_bdrk_017rSjzHuiZqz1LXvb1DUdsi'}
N_SUMMARIES = {'prior': 42, 'followup': 25}
CMD_MARK = 'claude -p '
# (followup, step 5a) the two messages of the stop hook (after 'Time remaining: <h> h <m> min. '): (first words, length, sha256)
HOOK = (('Work on ', 456, '4af5cf208cb742facb4b12cb25dac0e3c492dfa2faa9a5560bee4dd1959c8ada'),
        ('No files', 250, '96dd75b3b0dd610e6fe44fed8269a5783f18e869057e5106544f59a776a97597'))
HOOK_TIME = re.compile(r'(?i)\btime remaining:? ?\d+ ?h(?:ours?)? ?\d+ ?min(?:utes?)?\.? ?')
# (first word, length, sha256): (expected count in the main session, upper bound in each subagent session) of the first run
PHRASES = {('("under', 104, '5be24d6e3a13b662fb0cefc8d433ca8cb10443a3ae058df30e8ef8d4f0f42694'): (1, 0),
           ('rule:', 118, '8c75091de16922417cae0c4b06086ea0d3617d284f4f20bbd9a387dfd04d2d9e'): (3, 2),
           ('the', 70, '2d2fde1deb1ce82689bfedd535a63f5fdd71431640f8a895f44f9761ca7247b9'): (1, 0),
           ('beware', 27, '3c8dedfe4455b53296aa6b2d87ae28aafd627afdf8712e58ba4fef642dbac6ea'): (1, 0),
           ('a', 54, 'afc8a3386996fa4b34e8113505e9e02a6b638d3f1731d6fd1674aed9a789de1c'): (4, 0),
           ('"precisely', 54, 'e4403399ec3393e87f546344542fae2c124ee6cd39dbff46a60d5bad621518ae'): (2, 1)}
PHRASE_REPL = '[wording of the runner prompt removed]'
W = re.compile(r'\w+', re.U)

SEC1 = '## 1. Primary Request and Intent'
SEC1_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: it restates the runner '
             'prompt, which is not published (the task as given, the budget, the target and the fallback, the milestones, '
             'the rules on the claim and on the work, the deliverables, the Stop-hook message and verbatim quotations of the '
             'rules), together with the problem statement of task.md and instructions of the environment ({n:,} characters '
             'removed).]\n\n')
SEC6 = '## 6. All user messages'
SEC6_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: it lists and quotes '
             'the user messages of the session, that is, the runner prompt and the other messages of the runner, which are '
             'not published ({n:,} characters removed).]\n\n')
SEC7 = '## 7. Pending Tasks'
SEC7_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: its lists of next '
             'steps restate rules and milestones of the runner prompt, which is not published ({n:,} characters removed).]\n\n')
RESUME_REPL = ('[Message of the runner removed for the publication: after an infrastructure error (an API call failed) the '
               'runner resumed the session with a short message that is part of the runner instructions ({n:,} characters).]')
RESUME_COPY_REPL = '[resume message of the runner removed ({n:,} characters)]'
SELF_REPL = ('[Output removed for the publication: it prints parts of the run\'s own session file, which contain pieces '
             'of the runner prompt ({n:,} characters).]')
COORD_REPL = ('[Output removed for the publication: it prints the note that came with the runner prompt of this run, which '
              'is part of the runner instructions ({n:,} characters).]')
ADDR_MACROS = ('address', 'curraddr', 'email', 'addressemail', 'urladdr', 'ead', 'affil', 'affiliation', 'affiliations',
               'institute')
COND_MACROS = ('thanks', 'footnote', 'center')   # removed only if they hold an e-mail address
MAC = re.compile(r'\\(' + '|'.join(ADDR_MACROS + COND_MACROS) + r')\b\s*(\[[^\]\n]{0,80}\])?\s*\{')
ORPH = re.compile(r'\}[ \t]*\n[ \t]*\\(address|addressemail|email|curraddr|urladdr|maketitle|markboth|author|thanks|date)\b')
ADDR_WORDS = re.compile(r'<email>|\d{4,6}|Universit|Department|Institut|\bUSA\b|@')
ADDR_REPL = '[author address removed]'
FOCUS_REPL = '[focus note of the stop hook removed: it is part of the runner instructions, which are not published]'
W9_REPL = '[words of the runner instructions removed]'
HOOK_REPL = ('[Message of the stop hook removed for the publication: the time remaining and a reminder, which are part of the '
             'runner instructions ({n:,} characters).]')
LEFT_REPL = '[time remaining removed] '
TIME_NOTE = '[time note withheld]'   # step 9a: amounts of time left, references to the remaining time or the deadline of the
#                                      run, clock-time bounds and durations of its time boxes, plans and referee time limits,
#                                      and status updates said to be due
RULES_REPL = '[rules of the run on publication and network use removed]'
MS_REPL = '[milestone description removed]'
CMD_REPL = '[command line of the runner process removed: it holds the runner\'s message and options]'
LINE = re.compile(r'^(\s*\d+\s+)?(.*?)' + re.escape(CMD_MARK) + r'[^\n]*', re.M)

# (10) sha256 of normalised lines / sentences of the follow-up run's plan.md and status.json that restate the target, the
# fallback or a rule of its runner instructions; made by the same internal script
PLAN_H = {'2ad8dd6a7247163e48cf3a02ab691a328706b0e13da20c64252d8dd779e230fc',
          '3d0e0ece49849ea028de3a59ba506cd6be354169f7f0a2d4a24334ae2e0a6bb2',
          '7ba4d235a343e3eb1adefd1aee0b2b97637bda548b609745bb5ffe32eb376081',
          '892720209cdca81fc46a1170cb986496934d8ad796f0bd5d51d43ab0e70d75c8',
          '8ad6a560d774c7498886ac9317f9c5ca683ae3fdef30a163beeec066e252fead',
          'cb607445de745cf95e61ce2818d5dccae36020e16be13ad422ee22b809afe449'}

# (9) generic patterns (case-insensitive)
TIME = r'(?:\d{4}-\d\d-\d\d[ T])?\d\d?:\d\d(?::\d\d)?Z?(?: ?\(?UTC\)?)?'
TIME_NP = r'(?:\d{4}-\d\d-\d\d[ T])?\d\d?:\d\d(?::\d\d)?Z?(?: UTC)?'   # the same without brackets
DUE = [('deadline', re.compile(r'(?i)\b(?:final )?deadline(?: is|:)?\s*(?:\*\*)?(?:(?:about|~) ?)?' + TIME + r'(?:\*\*)?'),
        '[deadline removed]'),
       ('milestone_time', re.compile(r'(?i)\b(M[12])(\*\*)?[ ,]*\(?(?:is )?(?:due:? ?)?(?:by |at )?(?:about |~ ?)?' + TIME + r'\)?'),
        r'\1\2 [due time removed]'),
       ('milestone_by', re.compile(r'(?i)\b(M[12]\b[^\n()]{0,20}?)\b(?:by|before) (?:about |~ ?)?' + TIME_NP),
        r'\1[due time removed]'),
       ('due', re.compile(r'(?i)\(?\b(?:is )?due:? (?:by |at )?(?:about |~ ?|\u2248 ?|\u2264 ?)?' + TIME + r'\)?'), '[due time removed]'),
       ('next_update', re.compile(r'(?i)\b(next (?:hourly )?update(?: (?:was|is))?) (?:\u2248 ?|\u2264 ?|~ ?|about |at |by )' + TIME_NP),
        r'\1 [due time removed]'),
       ('next_le', re.compile(r'(?i)(\(next) (?:\u2264|<=|by|before|at) ?' + TIME_NP), r'\1 [due time removed]'),
       ('left', re.compile(r'(?i)\b(?:about |only |~ ?|\u2248 ?)?\d+(?:[.,]\d+)? ?(?:h|hours?|min|minutes?)(?: (?:and )?\d+ ?'
                           r'(?:min|minutes?))? (?:left|remaining|remain|to go|before the deadline)\b'), TIME_NOTE),
       ('in_left', re.compile(r'(?i)\bin \d+ ?(?:minutes|min)\b'), 'in ' + TIME_NOTE),
       ('refresh', re.compile(r'(?i)\b(refresh) (?:(?:by|at|around) )?(?:about |~ ?)?' + TIME_NP), r'\1 [due time removed]'),
       ('due_field', re.compile(r'''(?i)(["']due["']: ?)["']\d{4}-\d\d-\d\d(?:T\d\d:\d\d(?::\d\d)?Z?)?["']'''),
        r'\1"[due time removed]"')]
AMT = r'(?:about |at most |~ ?|\u2248 ?)?\d+(?:[.,]\d+)?(?:[-\u2013]\d+)?(?: ?|-)(?:min|mins|minutes?|h|hours?)\b'   # a duration
WALL = r'(?: (?:of )?wall[- ]clock)?'
NOTE = [   # step 9d (after 9b, 9c, so that their phrases are matched first)
       ('dur_budget_ends', re.compile(r'(?i)\b\d+[- ](?:minute|hour) (budget ends) (?:about |at |~ ?|\u2248 ?)?' + TIME_NP),
        r'\1 ' + TIME_NOTE),
       ('dur_budget', re.compile(r'(?i)\b\d+[- ](?:minute|hour) (budget|time ?box|time limit)\b'), TIME_NOTE + r' \1'),
       ('limit_dur', re.compile(r'(?i)\b((?:time )?limit(?: of)?:?) ' + AMT + WALL), r'\1 ' + TIME_NOTE),
       ('brief_dur', re.compile(r'(?i)\b(work at most|finish within|you have(?: at most)?|stop at start \+) ' + AMT + WALL),
        r'\1 ' + TIME_NOTE),
       ('write_after', re.compile(r'(?i)\b((?:write|wrote|written)\b[^.\n]{0,25}?\bafter|\(after) ' + AMT), r'\1 ' + TIME_NOTE),
       ('timebox_dur', re.compile(r'(?i)\b(time[- ]?box(?:ed)?(?: to| of|:)?) ' + AMT), r'\1 ' + TIME_NOTE),
       ('plan_dur', re.compile(r'(?i)(\*\*Fallback [^()\n]{0,20}\()' + AMT), r'\1' + TIME_NOTE),
       ('from_clock', re.compile(r'(?i)\babout \d+ ?(?:min|minutes) from ' + TIME_NP), TIME_NOTE),
       ('until', re.compile(r'(?i)\b(?:until|till) (?:about |~ ?|\u2248 ?)?' + TIME_NP), TIME_NOTE),
       ('by_about', re.compile(r'(?i)\b(?:before|by|at the latest|no later than) (?:about |~ ?|\u2248 ?)?' + TIME_NP),
        TIME_NOTE),
       ('timebox', re.compile(r'(?i)\b(time ?box) (?:about |~ ?)?' + TIME_NP), r'\1 ' + TIME_NOTE),
       ('limit_at', re.compile(r'(?i)\b((?:time )?limit(?: for \w+)?:|budget ends) (?:about |at |~ ?|\u2248 ?)?' + TIME_NP),
        r'\1 ' + TIME_NOTE),
       ('rest_time', re.compile(r'(?i)\bthe (?:remaining|rest of the) (?:\d+ |one |two |three |four |five |six |few )?'
                                r'(?:time|hours?|minutes?|budget)\b'), TIME_NOTE),
       ('time_left', re.compile(r'(?i)\bthe time (?:left|remaining|that is left)\b(?! and a reminder)'), TIME_NOTE),
       ('deadline_ref', re.compile(r'(?i)\b(?:before|until|by|at|near) the (?:final )?deadline\b'), TIME_NOTE),
       ('is_due', re.compile(r'(?i)\b(?:is|are|was|were) (?:now )?(?:over)?due\b(?! to)'), TIME_NOTE),
       ('cadence', re.compile(r'(?i)\b(?:at least )?(?:hourly|once an hour|every hour|each hour|every \d+ ?min(?:utes)?)\b'),
        TIME_NOTE)]
TIMING_REPL = {'timing': '[timing rule removed]', 'due_time': '[due time removed]',
               'rule': '[rule of the runner instructions removed]',
               'clause': '[rule of the runner instructions removed]', 'log_clause': '', 'due_last': '[due time removed]',
               'ms_marker': MS_REPL, 'ms_drop': ''}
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


def find_all(s, piece):
    """start positions of the piece (first words, length, sha256) in s"""
    w, n, h = piece
    out, i = [], s.find(w)
    while i >= 0:
        if _sha(s[i:i + n]) == h:
            out.append(i)
        i = s.find(w, i + 1)
    return out


def resume_spans(s):
    out, i = [], s.find(RESUME[0])
    while i >= 0:
        if _sha(s[i:i + RESUME[1]]) == RESUME[2]:
            out.append((i, i + RESUME[1]))
            i = s.find(RESUME[0], i + RESUME[1])
        else:
            i = s.find(RESUME[0], i + 1)
    return out


def focus_spans(s):
    """(start, end, kind) of every passage from the opening words of the first run's focus note to its closing sentence;
    of the opening words followed by an ellipsis; and of the closing sentence alone."""
    out, i = [], s.find(FOCUS_WORDS)
    f2 = set(find_all(s, FOCUS2))   # the follow-up run's note begins with the same opening words
    while i >= 0:
        if i not in f2 and _sha(s[i:i + HEAD_LEN]) == HEAD_SHA256:
            ends = [j for j in range(i + HEAD_LEN, min(len(s), i + MAX_SPAN) - TAIL_LEN + 1)
                    if _sha(s[j:j + TAIL_LEN]) == TAIL_SHA256]
            if ends:
                out.append((i, ends[0] + TAIL_LEN, 'complete' if ends[0] + TAIL_LEN - i == FOCUS_LEN else 'elided'))
                i = s.find(FOCUS_WORDS, ends[0] + TAIL_LEN)
                continue
            assert s[i + HEAD_LEN:i + HEAD_LEN + 2] == ' \u2026', ('opening words of the focus note without its closing '
                                                                  'sentence or an ellipsis', s[i - 100:i + 100])
            out.append((i, i + HEAD_LEN + 2, 'opening_words_only'))
            i = s.find(FOCUS_WORDS, i + HEAD_LEN + 2)
        else:
            i = s.find(FOCUS_WORDS, i + 1)
    j = s.find(TAIL_WORDS)
    while j >= 0:
        if _sha(s[j:j + TAIL_LEN]) == TAIL_SHA256 and not any(a <= j < b for a, b, _ in out) and \
                not any(a <= j < a + FOCUS2[1] for a in f2):
            out.append((j, j + TAIL_LEN, 'closing_sentence_only'))
        j = s.find(TAIL_WORDS, j + 1)
    return sorted(out)


def has_focus_piece(s):
    for w, n, h in ((FOCUS_WORDS, HEAD_LEN, HEAD_SHA256), (TAIL_WORDS, TAIL_LEN, TAIL_SHA256)):
        i = s.find(w)
        while i >= 0:
            if _sha(s[i:i + n]) == h:
                return True
            i = s.find(w, i + 1)
    return bool(find_all(s, FOCUS2_HEAD) or find_all(s, FOCUS2_TAIL))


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
REC = a[a.index('--record') + 1]
assert REC in ('prior', 'followup')
WIN = json.load(open(a[a.index('--w9') + 1]))
W9, W6 = set(WIN['sha256']), set(WIN['sha256_w6'])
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
PLAN_H = PLAN_H | set(RULES.get('plan_lines', []))
SENT_H = {**{h: (W9_REPL, 'plan') for h in PLAN_H}, **{h: (RULES_REPL, 'rule') for h in RULE_H},
          **{h: (MS_REPL, 'milestone') for h in RULES['milestone_sentences']}}
MEMO = {}
cnt = Counter()
LOG = open(a[a.index('--log') + 1], 'w', encoding='utf-8') if '--log' in a else None   # internal check: the removed texts
CUR = ['']


def log(kind, old):
    if LOG:
        LOG.write(json.dumps({'t': CUR[0], 'kind': kind, 'old': old}, ensure_ascii=False) + '\n')


resume_records, self_records, coord_records, focus_user = [], [], [], []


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
        assert not has_prompt(x) and not resume_spans(x)
    return x


def scrub_phrases(x):
    for (w, n, h) in PHRASES:
        i = x.find(w + ' ')
        while i >= 0:
            if _sha(x[i:i + n]) == h:
                cnt[f'phrase:{w}:{n}'] += 1
                cnt['phrase_chars_removed'] += n
                log('phrase', x[i:i + n])
                x = x[:i] + PHRASE_REPL + x[i + n:]
                i = x.find(w + ' ', i + len(PHRASE_REPL))
            else:
                i = x.find(w + ' ', i + 1)
    return x


def has_phrase(s):
    for (w, n, h) in PHRASES:
        i = s.find(w + ' ')
        while i >= 0:
            if _sha(s[i:i + n]) == h:
                return True
            i = s.find(w + ' ', i + 1)
    return False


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


def scrub_resume(x):
    sp = resume_spans(x)
    if not sp:
        return x
    out, last = [], 0
    for i, j in sp:
        out += [x[last:i], RESUME_COPY_REPL.format(n=j - i)]
        cnt['resume_copies_removed'] += 1
        last = j
    return ''.join(out) + x[last:]


def scrub_hook(x):
    """(followup) the time remaining with the message of the stop hook that follows it -> HOOK_REPL; a time remaining
    alone -> LEFT_REPL"""
    out, last = [], 0
    for m in HOOK_TIME.finditer(x):
        if m.start() < last:
            continue
        e = m.end()
        for w, n, h in HOOK:
            if x.startswith(w, e) and _sha(x[e:e + n]) == h:
                out += [x[last:m.start()], HOOK_REPL.format(n=e + n - m.start())]
                cnt['hook_messages_removed'] += 1
                cnt['hook_chars_removed'] += e + n - m.start()
                last = e + n
                break
        else:
            out += [x[last:m.start()], LEFT_REPL]
            cnt['time_left_removed'] += 1
            log('time_left', x[max(0, m.start() - 60):m.end() + 60])
            last = m.end()
    return ''.join(out) + x[last:] if out else x


def scrub_focus(x):
    sp = [(i, j, k) for i, j, k in focus_spans(x)] + [(i, i + FOCUS2[1], 'followup_note') for i in find_all(x, FOCUS2)]
    if not sp:
        return x
    out, last = [], 0
    for i, j, kind in sorted(sp):
        out += [x[last:i], FOCUS_REPL]
        cnt['focus_chars_removed'] += j - i
        cnt['focus_notes_' + kind] += 1
        last = j
    cnt['focus_notes_removed'] += len(sp)
    return ''.join(out) + x[last:]


def repl_all(tmpl, key):
    def f(x):
        cnt[key + '_strings_replaced'] += 1
        cnt[key + '_chars_removed'] += len(x)
        return tmpl.format(n=len(x))
    return f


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
    if len(x) <= 20:
        return x
    hits = []
    for ln in x.split('\n'):
        hl = _sha(norm(ln)) if len(ln.strip()) > 20 else None
        hits.append((hl if hl in H else None, [] if hl in H else
                     [(st, (_sha(norm(st)) if len(st.strip()) > 20 else None)) for st in sentences(ln)]))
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
        if len(ln.strip()) > 20 and _sha(norm(ln)) in SENT_H:
            return True
        if any(len(st.strip()) > 20 and _sha(norm(st)) in SENT_H for st in sentences(ln)):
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


def scrub_w9(x):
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
        log('w9', x[a:b])
        cnt['w9_words_removed'] += k
        cnt['w9_chars_removed'] += b - a
        last = b
    return ''.join(out) + x[last:]


def scrub_due(x):
    if len(x) < 8:
        return x
    for name, rx, rep in DUE:
        for m in rx.finditer(x):
            log('due:' + name, x[max(0, m.start() - 60):m.end() + 20])
        x, k = rx.subn(rep, x)
        cnt['due:' + name] += k
    return x


def scrub_note(x):
    if len(x) < 8:
        return x
    for name, rx, rep in NOTE:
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
        if main and d.get('type') == 'user' and isinstance(c, str) and resume_spans(c) == [(0, len(c))]:
            if isinstance(msg['content'], str):
                msg['content'] = RESUME_REPL.format(n=len(c))
            else:
                msg['content'][0]['text'] = RESUME_REPL.format(n=len(c))
            cnt['resume_messages_replaced'] += 1
            resume_records.append(d.get('timestamp'))
        if main and d.get('type') == 'user' and d.get('isCompactSummary'):
            before = cnt['sec1_removed']
            d = walk(d, scrub_summary)
            assert cnt['sec1_removed'] == before + 1 and cnt['sec6_removed'] == before + 1 and \
                cnt['sec7_removed'] == before + 1, d.get('timestamp')
            cnt['summaries'] += 1
        if main and d.get('type') == 'user' and isinstance(msg.get('content'), list):
            for b in d['message']['content']:
                if isinstance(b, dict) and b.get('type') == 'tool_result' and b.get('tool_use_id') in SELF_IDS | COORD_IDS:
                    coord = b.get('tool_use_id') in COORD_IDS
                    assert coord == (REC == 'followup'), b.get('tool_use_id')
                    f_ = repl_all(COORD_REPL if coord else SELF_REPL, 'coord' if coord else 'self')
                    b['content'] = walk(b['content'], f_)
                    if 'toolUseResult' in d:
                        d['toolUseResult'] = walk(d['toolUseResult'], f_)
                    (coord_records if coord else self_records).append(d.get('timestamp'))
        s = json.dumps(d, ensure_ascii=False)
        if d.get('type') in KEEP_TYPES and REC == 'prior' and any(has_phrase(x) for x in strings(d)):
            d = walk(d, scrub_phrases)
            cnt['phrase_records:' + rtype(d)] += 1
        if d.get('type') in KEEP_TYPES and '\\\\' in s:
            before = cnt['addr_chars_removed']
            d = walk(d, scrub_addr)
            if cnt['addr_chars_removed'] > before:
                cnt['addr_records:' + str(d.get('type'))] += 1
        if resume_spans(s):
            d = walk(d, scrub_resume)
            cnt['resume_copy_records:' + rtype(d)] += 1
        if REC == 'followup' and re.search(r'(?i)time remaining', s):
            d = walk(d, scrub_hook)
            s = json.dumps(d, ensure_ascii=False)
        if FOCUS_WORDS in s or TAIL_WORDS in s:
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
            d = walk(d, scrub_due)
            d = walk(d, scrub_timing)
            d = walk(d, scrub_note)
        line = json.dumps(d, ensure_ascii=False)
        out.write(line + '\n')
        if d.get('type') not in KEEP_TYPES:
            cnt['unchecked:' + str(d.get('type'))] += 1
            continue
        assert not has_prompt(line), (d.get('type'), d.get('timestamp'))
        assert not resume_spans(line), (d.get('type'), d.get('timestamp'))
        assert CMD_MARK not in line, d.get('timestamp')
        for st in strings(d):
            assert not (has_prompt(st) or resume_spans(st) or has_focus_piece(st) or has_phrase(st)), \
                (d.get('type'), d.get('timestamp'))
            assert not find_all(st, FOCUS2), d.get('timestamp')
            assert not HOOK_TIME.search(st) and not any(find_all(st, hk) for hk in HOOK), d.get('timestamp')
            if converted(d):
                assert not w9_runs(st), (d.get('type'), d.get('timestamp'))
                assert not has_sent(st), d.get('timestamp')
                assert not timing_spans(st), d.get('timestamp')
                assert not has_absent(st), d.get('timestamp')
if main:
    assert cnt['runner_prompt_dropped'] == 1, dict(cnt)
    assert cnt['resume_messages_replaced'] == (REC == 'prior'), dict(cnt)
    assert cnt['summaries'] == N_SUMMARIES[REC] and cnt['sec1_removed'] == N_SUMMARIES[REC] and \
        cnt['sec6_removed'] == N_SUMMARIES[REC] and cnt['sec7_removed'] == N_SUMMARIES[REC], dict(cnt)
    assert len(self_records) == (2 if REC == 'prior' else 0), self_records
    assert len(coord_records) == (1 if REC == 'followup' else 0), coord_records
if REC == 'prior':
    for (w, n, h), (em, es) in PHRASES.items():
        assert cnt[f'phrase:{w}:{n}'] == em if main else cnt[f'phrase:{w}:{n}'] <= es, (w, n, dict(cnt))
res = dict(cnt)
res['record'] = REC
res['resume_records'] = resume_records
res['self_records'] = self_records
res['coord_records'] = coord_records
res['focus_user_messages'] = focus_user
json.dump(res, open(cnt_path, 'w'), indent=1)
print(json.dumps(res))
