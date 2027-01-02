#!/usr/bin/env python3
"""Remove the run's restatement of the runner target from the PC-6562 Codex stream (between the time-note pass and
codex_prep.py).

  python3 -I target_pass.py <in.jsonl.gz> <out.jsonl.gz> <counts.json> <paragraph.txt>

The run's plan.md has a section "## Target" whose one-paragraph body restates the target of the runner prompt in the
run's words. The runner prompt is not published, and neither is any restatement of it. The agent wrote the paragraph
once and later printed plan.md many times. So this pass removes the paragraph wherever it occurs: written in full,
printed in full, or printed cut short by the agent's own commands (for example by `cut` or `head -c`).

This file holds no text of the paragraph. The paragraph is read at run time from <paragraph.txt> (not published),
and its length and SHA-256 are checked against REF. In every string value of every line, each piece of text that
starts with the paragraph's first START characters and runs to the end of its line (or of the string) is replaced by
REPL. Each replaced piece must be a prefix of the paragraph, read with the shell quoting '"'"'^ as ^ (asserted).
Afterwards the first START characters of the paragraph occur in no string value (asserted). The number of pieces must
equal PIECES (asserted). Every other line is copied unchanged (re-serialized as JSON). The heading "## Target" is kept.
"""
import gzip, hashlib, json, sys
from collections import Counter

REF = (594, 'c6acc22c39022346662e3facaa0a5ab8846e7946cf3571281ed0085978a31059')   # length, sha256
START = 40
PIECES = 56
REPL = '[words of the runner instructions removed]'
src, dst, cnt_path, par_path = sys.argv[1:5]
ref = open(par_path, encoding='utf-8').read()
assert (len(ref), hashlib.sha256(ref.encode('utf-8')).hexdigest()) == REF
head = ref[:START]
cnt = Counter()


def scrub(s):
    parts, k = [], 0
    while (i := s.find(head, k)) >= 0:
        e = s.find('\n', i)
        e = len(s) if e < 0 else e
        piece = s[i:e]
        assert ref.startswith(piece.replace('"\'^', '^')), piece[-40:]
        cnt['pieces'] += 1
        cnt['pieces_full' if len(piece) >= len(ref) else 'pieces_cut_short'] += 1
        cnt['chars_removed'] += len(piece)
        parts += [s[k:i], REPL]
        k = e
    return ''.join(parts) + s[k:]


def walk(x):
    if isinstance(x, str):
        return scrub(x) if head in x else x
    if isinstance(x, list):
        return [walk(v) for v in x]
    if isinstance(x, dict):
        return {k: walk(v) for k, v in x.items()}
    return x


with gzip.open(src, 'rt', encoding='utf-8') as f, gzip.open(dst, 'wt', encoding='utf-8') as out:
    for line in f:
        cnt['lines'] += 1
        if head in line:
            d = walk(json.loads(line))
            line = json.dumps(d, ensure_ascii=False)
            assert head not in line
            cnt['lines_changed'] += 1
            it = d.get('item') or {}
            cnt[f"changed_{d.get('type')}_{it.get('type')}"] += 1
        out.write(line.rstrip('\n') + '\n')
assert cnt['pieces'] == PIECES, dict(cnt)
json.dump(dict(cnt), open(cnt_path, 'w'), indent=1)
print(json.dumps(dict(cnt), sort_keys=True))
