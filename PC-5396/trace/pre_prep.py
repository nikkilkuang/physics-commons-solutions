#!/usr/bin/env python3
"""Prepare one redacted Claude Code session file of the PC-5396 v2 run before runner/pctrace_prep.py.

  python3 -I pre_prep.py <redacted.jsonl.gz> <out.jsonl.gz> <counts.json> --cmd-records N [--main]

1. (--main only) Drop the runner prompt: the first user message of the main session file is the task prompt of the runner,
   which is not published. Every user record whose content is a string beginning with the runner prompt is dropped
   (asserted: exactly one). Same rule as in the PC-7995, PC-14983 and PC-13306 packages. So that this file does not contain the
   text of the prompt, its opening sentence is recognised by the length PROMPT_LEN and the sha256 PROMPT_SHA256 of that
   sentence (function is_start, has_prompt), not by the sentence itself.
2. (--main only) Remove the copy of the runner prompt from the compaction summaries. Each of the 5 compaction summaries
   of the main session has a section "## 1. Primary Request and Intent" that copies the opening message (the runner
   prompt), verbatim in large parts and paraphrased in others. (In the PC-7995 run the copy was in section 6; in this run
   section 6 only refers to section 1.) The body of that section, up to the next heading "## 2", is replaced by SEC_REPL
   (asserted: exactly 5 summaries, the opening sentence of the prompt occurs inside the section and nowhere else in the
   summary). The rest of each summary is kept.
3. Remove the runner's process command line from tool outputs. Some process listings (ps, pgrep) made by the main agent
   (two in this run; none in the subagent sessions) show the runner's own process, whose command line is `claude -p <the runner prompt>
   <runner options>` (cut by the terminal width in some listings, complete in others). In every string value of every
   record, each line that contains CMD_MARK is replaced by REPL, keeping a leading process id if there is one (asserted:
   exactly N records of type user, assistant or system are changed, N given by --cmd-records).
4. Replace obfuscated e-mail addresses. A TeX source that the run read writes an author address as a call of a macro that
   reverses its three arguments, `\\rot{...}{@}{...}`; the e-mail pattern of the redaction does not catch it. In every string
   value of every record, each such call (regular expression OBF) is replaced by `<email>` (asserted: none is left).
Afterwards the opening sentence of the runner prompt occurs in no user, assistant or system record (asserted). Every other record is copied unchanged
(re-serialized as JSON).
"""
import gzip, hashlib, json, re, sys
from collections import Counter

PROMPT_LEN = 73   # the opening sentence of the runner prompt: its length and sha256 (UTF-8)
PROMPT_SHA256 = 'e208916b5324dae28a066c0ec45dee5379f1fe9aa46e273fc40ca67d34ab8b48'
PROMPT_WORDS = 'You are '   # its first two words, where the search for it starts
CMD_MARK = 'claude -p ' + PROMPT_WORDS.strip()   # some listings cut the command line right after these words


def is_start(s):
    return hashlib.sha256(s[:PROMPT_LEN].encode('utf-8')).hexdigest() == PROMPT_SHA256


def has_prompt(s):
    i = s.find(PROMPT_WORDS)
    while i >= 0:
        if is_start(s[i:]):
            return True
        i = s.find(PROMPT_WORDS, i + 1)
    return False

REPL = '[command line of the runner process removed: it holds the runner prompt and the runner options]'
SEC = '## 1. Primary Request and Intent'
SEC_END = '\n## 2'
SEC_REPL = ('\n\n[The body of this section of the compaction summary is removed for the publication: it copies the runner '
            'prompt, which is not published ({n:,} characters removed).]\n\n')
OBF = re.compile(r'\\+rot\{(?:[^{}]|\{[^{}]*\})*\}\{@\}\{[^{}]*\}')   # \rot{..}{@}{..}, the first argument may hold {..} groups
LINE = re.compile(r'^(\s*\d+\s+)?(.*?)' + re.escape(CMD_MARK) + r'[^\n]*', re.M)
src, dst, cnt_path = sys.argv[1:4]
main = '--main' in sys.argv
n_cmd = int(sys.argv[sys.argv.index('--cmd-records') + 1])
cnt = Counter()
changed_records = []


def scrub_summary(x):
    if isinstance(x, str):
        if SEC in x and has_prompt(x):
            i = x.index(SEC) + len(SEC)
            j = x.index(SEC_END, i)
            assert has_prompt(x[i:j]) and not has_prompt(x[:i] + x[j:])
            cnt['summary_sections_removed'] += 1
            cnt['summary_chars_removed'] += j - i
            return x[:i] + SEC_REPL.format(n=j - i) + x[j:].lstrip('\n')
        return x
    if isinstance(x, list):
        return [scrub_summary(v) for v in x]
    if isinstance(x, dict):
        return {k: scrub_summary(v) for k, v in x.items()}
    return x


def scrub_obf(x):
    if isinstance(x, str):
        y, k = OBF.subn('<email>', x)
        cnt['obfuscated_addresses_replaced'] += k
        return y
    if isinstance(x, list):
        return [scrub_obf(v) for v in x]
    if isinstance(x, dict):
        return {k: scrub_obf(v) for k, v in x.items()}
    return x


def scrub(x):
    if isinstance(x, str):
        if CMD_MARK in x:
            def rep(m):
                cnt['cmdline_chars_removed'] += len(m.group(0)) - len(m.group(1) or '')   # characters of the removed line text
                return (m.group(1) or '') + REPL
            y, k = LINE.subn(rep, x)
            cnt['cmdline_lines_removed'] += k
            return y
        return x
    if isinstance(x, list):
        return [scrub(v) for v in x]
    if isinstance(x, dict):
        return {k: scrub(v) for k, v in x.items()}
    return x


with gzip.open(src, 'rt', encoding='utf-8') as f, gzip.open(dst, 'wt', encoding='utf-8') as out:
    for line in f:
        d = json.loads(line)
        cnt['records'] += 1
        if '{@}' in line:
            d = scrub_obf(d)
            line = json.dumps(d, ensure_ascii=False)
        c = (d.get('message') or {}).get('content') if isinstance(d.get('message'), dict) else None
        if isinstance(c, list) and len(c) == 1 and isinstance(c[0], dict) and c[0].get('type') == 'text':
            c = c[0].get('text')
        if main and d.get('type') == 'user' and isinstance(c, str) and is_start(c):
            cnt['runner_prompt_dropped'] += 1
            cnt['runner_prompt_chars'] += len(c)
            continue
        if main and d.get('type') == 'user' and d.get('isCompactSummary') and has_prompt(line):
            before = cnt['summary_sections_removed']
            d = scrub_summary(d)
            assert cnt['summary_sections_removed'] == before + 1, d.get('timestamp')
            line = json.dumps(d, ensure_ascii=False)
            cnt['summaries'] += 1
        if CMD_MARK in line:
            before = cnt['cmdline_lines_removed']
            d = scrub(d)
            line = json.dumps(d, ensure_ascii=False)
            assert cnt['cmdline_lines_removed'] > before and CMD_MARK not in line
            if d.get('type') in ('user', 'assistant', 'system'):
                changed_records.append({'type': d.get('type'), 'timestamp': d.get('timestamp')})
        if d.get('type') in ('user', 'assistant', 'system'):
            assert not has_prompt(line), (d.get('type'), d.get('timestamp'))
        s = json.dumps(d, ensure_ascii=False)
        assert not OBF.search(s), d.get('timestamp')
        out.write(s + '\n')
if main:
    assert cnt['runner_prompt_dropped'] == 1, dict(cnt)
    assert cnt['summaries'] == 5 and cnt['summary_sections_removed'] == 5, dict(cnt)
assert len(changed_records) == n_cmd, changed_records
res = dict(cnt)
res['cmdline_records'] = changed_records
json.dump(res, open(cnt_path, 'w'), indent=1)
print(json.dumps(res))
