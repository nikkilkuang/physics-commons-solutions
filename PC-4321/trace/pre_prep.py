#!/usr/bin/env python3
"""Prepare one redacted Claude Code session file of the PC-4321 v2 run before runner/pctrace_prep.py.

  python3 -I pre_prep.py <redacted.jsonl.gz> <out.jsonl.gz> <counts.json> --cmd-records N [--main]

1. (--main only) Drop the runner prompt: the first user message of the main session file is the task prompt of the runner,
   which is not published. Every user record whose content is a string beginning with the runner prompt is dropped
   (asserted: exactly one). So that this file does not contain the text of the prompt, its opening sentence is recognised
   by the length PROMPT_LEN and the sha256 PROMPT_SHA256 of that sentence (functions is_start, has_prompt), not by the
   sentence itself (as in the PC-7995 package).
2. (--main only) Remove the verbatim copy of the runner prompt from the compaction summaries. Each of the 46 compaction
   summaries of the main session has a section "## 6. All user messages" that copies the opening message (the runner
   prompt). The body of that section, up to the next heading "## 7", is replaced by SEC6_REPL (asserted: exactly 46
   summaries).
2b. (--main only; after audit 1) Remove the passages of the compaction summaries that restate or quote the runner prompt,
   recognised by their place in the summary or by a generic pattern, not by their words:
   - in section "## 1. Primary Request and Intent" of all 46 summaries, the opening paragraph and the list directly after
     it (the task as given, the fallback, the budget and deadline, the milestones with their due times, the deliverables
     and how often status.json is updated), by INTENT_REPL (asserted: 46, each list with 4 or 5 items);
   - quotations of the prompt introduced as a rule of the user (`user's rule` followed by a quotation in double quotes),
     by QUOTE_REPL (asserted: 3, in sections 9 of the second to fourth summary);
   - four short pieces of the prompt's wording, recognised by their first word, length and sha256 (PHRASES), by
     PHRASE_REPL: two parentheticals in the pending-task lists that restate one sentence of the prompt (asserted: 9 and 4),
     a clause of the prompt in the second summary that is not a quotation of the run (1), and the name of one of the
     prompt's rules where it is quoted in double quotes (3).
   The rest of each summary (the run's own account of its work, its claim and its state) is kept.
3. Remove the runner's process command line from tool outputs. Some process listings (ps, pgrep) made by the main agent
   and by four referee subagents show the runner's own process, whose command line is `claude -p <the runner prompt>
   <runner options>` (cut by the terminal width in some listings, complete in others). In every string value of every
   record, each line that contains CMD_MARK is replaced by REPL, keeping a leading process id if there is one (asserted:
   exactly N records of type user, assistant or system are changed, N given by --cmd-records).
4. Remove the focus note of the stop hook. The stop hook of the runner appends a short focus note, read from a file of the
   runner, to its "Time remaining" message; the note also appears in the hook's status records and in the later compaction
   summaries, which in five places quote it with its middle part elided ("<opening words> … <closing sentence>"). In every
   string value of every record, each passage that runs from the opening words of the note (HEAD_LEN characters) to its
   closing sentence (TAIL_LEN characters), at most MAX_SPAN characters long, is replaced by FOCUS_REPL. Both pieces are
   recognised by their length and sha256, not by their text.
Afterwards neither the opening sentence of the runner prompt nor the focus note occurs in any user, assistant, system or
attachment record (asserted). Every other record is copied unchanged (re-serialized as JSON).
"""
import gzip, hashlib, json, re, sys
from collections import Counter

PROMPT_LEN = 73   # the opening sentence of the runner prompt: its length and sha256 (UTF-8)
PROMPT_SHA256 = 'e208916b5324dae28a066c0ec45dee5379f1fe9aa46e273fc40ca67d34ab8b48'
PROMPT_WORDS = 'You are '   # its first two words, where the search for it starts
CMD_MARK = 'claude -p ' + PROMPT_WORDS.strip()   # some listings cut the command line right after these words
HEAD_LEN = 53   # the focus note of the stop hook: length and sha256 (UTF-8) of its opening words and of its closing sentence
HEAD_SHA256 = 'cc7c3eea2181dd38f09d3514b920dc7fc5124176710293e4647bb111e79a20c4'
TAIL_LEN = 81
TAIL_SHA256 = 'cf6f629552e45457ecdd865893b489fd4077f599f8e6be6987855d87e2c31a52'
MAX_SPAN = 200   # the complete note has 192 characters
FOCUS_WORDS = 'Work on '   # its first two words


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


def focus_spans(s):
    """(start, end) of every passage from the opening words of the focus note to its closing sentence."""
    out, i = [], s.find(FOCUS_WORDS)
    while i >= 0:
        if _sha(s[i:i + HEAD_LEN]) == HEAD_SHA256:
            ends = [j for j in range(i + HEAD_LEN, min(len(s), i + MAX_SPAN) - TAIL_LEN + 1)
                    if _sha(s[j:j + TAIL_LEN]) == TAIL_SHA256]
            assert ends, ('opening words of the focus note without its closing sentence', s[i - 100:i])
            out.append((i, ends[0] + TAIL_LEN))
            i = s.find(FOCUS_WORDS, ends[0] + TAIL_LEN)
        else:
            i = s.find(FOCUS_WORDS, i + 1)
    return out


def has_focus_piece(s):
    """True if the opening words or the closing sentence of the focus note occur anywhere in s."""
    i = s.find(FOCUS_WORDS)
    while i >= 0:
        if _sha(s[i:i + HEAD_LEN]) == HEAD_SHA256:
            return True
        i = s.find(FOCUS_WORDS, i + 1)
    i = s.find('If a ')
    while i >= 0:
        if _sha(s[i:i + TAIL_LEN]) == TAIL_SHA256:
            return True
        i = s.find('If a ', i + 1)
    return False


REPL = '[command line of the runner process removed: it holds the runner prompt and the runner options]'
SEC6 = '## 6. All user messages'
SEC6_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: it copies the runner '
             'prompt, which is not published ({n:,} characters removed).]\n\n')
INTENT = '## 1. Primary Request and Intent'
INTENT_REPL = ('[Removed for the publication: the opening paragraph of this section and the list after it restate the runner '
               'prompt, which is not published (the task as given, the fallback, the budget and deadline, the milestones and '
               'their due times, the deliverables) ({n:,} characters).]')
INTENT_BLOCK = re.compile(r'\s*[^\n]+\n(?:\s*\n)?((?:- [^\n]*\n?(?:  [^\n]*\n?)*)+)')   # a paragraph, then a list
QUOTE = re.compile(r"(user's rule:? )[\"\u201c][^\"\u201d\n]*[\"\u201d]")
QUOTE_REPL = '[quotation of the runner prompt removed ({n:,} characters)]'
PHRASES = {('quality', 48, 'd6b9e6c20bdc56ec8873f509961d3faa2fca0f4a32f47a8a256b913300541ed8'): (9, '()'),   # (first word,
           ('no', 31, '9169aef8f2600bea2ae1d7925b1f622d71b6a94036a265cf69c69e86a94cc6e8'): (4, '()'),        # length, sha256):
           ('since', 33, 'f357007896535e40879410966dcae008a07bda8cd24e733cb26c650bfe7ad9bc'): (1, None),     # (expected count,
           ('no', 15, 'fa173cf3c0251e9a01f2e92250bc5f49299d9e945807be23497384e1f06aaf2a'): (3, '""')}       # enclosing pair)
PHRASE_REPL = '[wording of the runner prompt removed]'
FOCUS_REPL = '[focus note of the stop hook removed: it is part of the runner instructions, which are not published]'
LINE = re.compile(r'^(\s*\d+\s+)?(.*?)' + re.escape(CMD_MARK) + r'[^\n]*', re.M)
src, dst, cnt_path = sys.argv[1:4]
main = '--main' in sys.argv
n_cmd = int(sys.argv[sys.argv.index('--cmd-records') + 1])
cnt = Counter()
changed_records = []
focus_records = []


def walk(x, f):
    if isinstance(x, str):
        return f(x)
    if isinstance(x, list):
        return [walk(v, f) for v in x]
    if isinstance(x, dict):
        return {k: walk(v, f) for k, v in x.items()}
    return x


def scrub_summary(x):
    if SEC6 in x and has_prompt(x):
        i = x.index(SEC6) + len(SEC6)
        j = x.index('\n## 7', i)
        assert has_prompt(x[i:j]) and not has_prompt(x[:i] + x[j:])
        cnt['summary_sections_removed'] += 1
        cnt['summary_chars_removed'] += j - i
        return x[:i] + SEC6_REPL.format(n=j - i) + x[j:].lstrip('\n')
    return x


def scrub_para(x):
    """Step 2b on one string value of a compaction summary."""
    if INTENT not in x:
        return x
    i = x.index(INTENT) + len(INTENT) + 1
    j = x.index('\n## 2.', i)
    m = INTENT_BLOCK.match(x, i, j)
    assert m and 4 <= len(re.findall(r'^- ', m.group(1), re.M)) <= 5 and not x[m.end():j].lstrip().startswith('- ')
    cnt['intent_blocks_removed'] += 1
    cnt['intent_chars_removed'] += m.end() - i
    x = x[:i] + '\n' + INTENT_REPL.format(n=m.end() - i) + '\n\n' + x[m.end():].lstrip('\n')

    def q(m):
        cnt['quotes_removed'] += 1
        cnt['quote_chars_removed'] += len(m.group(0)) - len(m.group(1))
        return m.group(1) + QUOTE_REPL.format(n=len(m.group(0)) - len(m.group(1)))
    x = QUOTE.sub(q, x)

    for (w, n, h), (_, pair) in PHRASES.items():
        i = x.find(w + ' ')
        while i >= 0:
            if _sha(x[i:i + n]) == h and (pair is None or (x[i - 1] == pair[0] and x[i + n] == pair[1])):
                cnt[f'phrase:{w}:{n}'] += 1
                cnt['phrase_chars_removed'] += n
                x = x[:i] + PHRASE_REPL + x[i + n:]
                i = x.find(w + ' ', i + len(PHRASE_REPL))
            else:
                i = x.find(w + ' ', i + 1)
    return x


def scrub_cmd(x):
    if CMD_MARK in x:
        def rep(m):
            cnt['cmdline_chars_removed'] += len(m.group(0)) - len(m.group(1) or '')   # characters of the removed line text
            return (m.group(1) or '') + REPL
        y, k = LINE.subn(rep, x)
        cnt['cmdline_lines_removed'] += k
        return y
    return x


def scrub_focus(x):
    sp = focus_spans(x)
    if not sp:
        return x
    out, last = [], 0
    for i, j in sp:
        out += [x[last:i], FOCUS_REPL]
        cnt['focus_chars_removed'] += j - i
        cnt['focus_notes_complete' if j - i == 192 else 'focus_notes_elided'] += 1
        last = j
    cnt['focus_notes_removed'] += len(sp)
    return ''.join(out) + x[last:]


KEEP_TYPES = ('user', 'assistant', 'system', 'attachment')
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
        if main and d.get('type') == 'user' and d.get('isCompactSummary') and has_prompt(line):
            before = cnt['summary_sections_removed']
            d = walk(d, scrub_summary)
            assert cnt['summary_sections_removed'] == before + 1, d.get('timestamp')
            before = cnt['intent_blocks_removed']
            d = walk(d, scrub_para)
            assert cnt['intent_blocks_removed'] == before + 1, d.get('timestamp')
            line = json.dumps(d, ensure_ascii=False)
            cnt['summaries'] += 1
        if CMD_MARK in line:
            before = cnt['cmdline_lines_removed']
            d = walk(d, scrub_cmd)
            line = json.dumps(d, ensure_ascii=False)
            assert cnt['cmdline_lines_removed'] > before and CMD_MARK not in line
            if d.get('type') in ('user', 'assistant', 'system'):
                changed_records.append({'type': d.get('type'), 'timestamp': d.get('timestamp')})
        if FOCUS_WORDS in line or 'If a ' in line:
            before = cnt['focus_notes_removed']
            d = walk(d, scrub_focus)
            if cnt['focus_notes_removed'] > before:
                line = json.dumps(d, ensure_ascii=False)
                key = d.get('type') + (':' + d['subtype'] if d.get('subtype') else '') + \
                    (':' + d['attachment'].get('type', '') if d.get('type') == 'attachment' else '') + \
                    (':compaction_summary' if d.get('isCompactSummary') else '')
                cnt['focus_records:' + key] += 1
                if d.get('type') == 'user' and not d.get('isCompactSummary'):
                    focus_records.append(d.get('timestamp'))
        if d.get('type') in KEEP_TYPES:
            assert not has_prompt(line), (d.get('type'), d.get('timestamp'))
            assert not has_focus_piece(line), (d.get('type'), d.get('timestamp'))
        out.write(json.dumps(d, ensure_ascii=False) + '\n')
if main:
    assert cnt['runner_prompt_dropped'] == 1, dict(cnt)
    assert cnt['summaries'] == 46 and cnt['summary_sections_removed'] == 46, dict(cnt)
    assert cnt['intent_blocks_removed'] == 46 and cnt['quotes_removed'] == 3, dict(cnt)
    assert all(cnt[f'phrase:{k[0]}:{k[1]}'] == v[0] for k, v in PHRASES.items()), dict(cnt)
assert len(changed_records) == n_cmd, changed_records
res = dict(cnt)
res['cmdline_records'] = changed_records
res['focus_user_messages'] = focus_records
json.dump(res, open(cnt_path, 'w'), indent=1)
print(json.dumps(res))
