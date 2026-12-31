#!/usr/bin/env python3
"""Drafting check (ours, 2026-12-31): re-read the check.py outputs of our evaluation and recompute every number that the issue
quotes from them, with the constants of the task's check.py (read from its source text). Stdlib only, no model is run.

  python3 -I recheck_numbers.py <check.py of the task> <folder with the check.py outputs> <out.json>

For each submitted model (seeds 1, 2, 3 of both tracks) it takes the per-signal TPR at 1e-5 and its bootstrap error from the
JSON block that check.py prints, and computes in units of the combined error:
  gain over the line      (TPR - line) / sqrt(sigma^2 + line_sigma^2)
  gain over untrained     (TPR - untrained) / sqrt(sigma^2 + untrained_sigma^2)
  loss below the line     (line - TPR) / sigma
and the at-line condition TPR >= max(line, untrained), as in check.py's record rule (task.md section 9). It also compares the
level-0, level-1 and level-2 JSON blocks and the verdict lines.
"""
import ast, json, math, re, sys

chk, d, out = sys.argv[1:4]
src = open(chk).read()


def const(name):
    m = re.search(r'^' + name + r' = (\{.*?\})\n', src, re.S | re.M)
    return ast.literal_eval(m.group(1))


LINES, LSIG, UNTR = const('LINES_V2'), const('LINE_SIGMA'), const('UNTRAINED')
SIG = ['Ato4l', 'leptoquark', 'hToTauTau', 'hChToTauNu']


def load(name):
    t = open(f'{d}/{name}.txt').read()
    lines = t.strip().splitlines()
    verdict = json.loads(lines[-1])
    block = json.loads(t[t.find('{'):t.rfind('\n{"valid"')])
    return block, verdict


res = {'constants': {'lines': LINES, 'line_sigma': LSIG, 'untrained': UNTR}, 'models': {}, 'same_blocks': {}, 'verdicts': {}}
runs = {'open': ['L0_open', 'L0_open_seed2', 'L0_open_seed3'], 'budget10k': ['L0_b10k', 'L0_b10k_seed2', 'L0_b10k_seed3']}
tpr = {}
for tr, names in runs.items():
    for k, n in enumerate(names, 1):
        b, v = load(n)
        r = {}
        for q in SIG:
            t, s = b['per_signal'][q]['tpr_at_1e-5_percent'], b['per_signal'][q]['tpr_at_1e-5_sigma_percent']
            tpr[(tr, k, q)] = t
            r[q] = {'tpr': t, 'sigma': s,
                    'gain_vs_line': (t - LINES[q]) / math.hypot(s, LSIG[q]),
                    'gain_vs_untrained': (t - UNTR[q][0]) / math.hypot(s, UNTR[q][1]),
                    'loss_vs_line': (LINES[q] - t) / s,
                    'at_line': t >= max(LINES[q], UNTR[q][0]),
                    'ratio_to_line': t / LINES[q],
                    'n_signal': b['per_signal'][q]['n_signal'], 'auc': b['per_signal'][q]['auc'],
                    'tpr_1e-4': b['per_signal'][q]['tpr_at_1e-4_percent']}
        res['models'][f'{tr} seed {k}'] = {'per_signal': r, 'threshold': b['threshold'], 'k_background_above': b['k_background_above'],
                                           'n_test_background': b['n_test_background'], 'gm': b['gm_tpr_percent'],
                                           'gm_sigma': b['gm_tpr_sigma_percent'], 'params': b['params'],
                                           'at_line_signals': [q for q in SIG if r[q]['at_line']]}
        res['verdicts'][n] = v
for tr, (a, b, c) in {'open': ('L0_open', 'L1_open', 'L2_open'), 'budget10k': ('L0_b10k', 'L1_b10k', 'L2_b10k')}.items():
    A, B, C = load(a), load(b), load(c)
    res['same_blocks'][tr] = {'L0 == L1': A[0] == B[0], 'L0 == L2': A[0] == C[0]}
    res['verdicts'][b], res['verdicts'][c] = B[1], C[1]
# the budget10k student against the open ensemble of the same seed
res['student_above_ensemble'] = {f'seed {k}': {q: tpr[('budget10k', k, q)] > tpr[('open', k, q)] for q in SIG} for k in (1, 2, 3)}
json.dump(res, open(out, 'w'), indent=1)
for m, v in res['models'].items():
    print(m, 'at line:', v['at_line_signals'], 'k', v['k_background_above'])
    for q, r in v['per_signal'].items():
        print(f"  {q:11s} {r['tpr']:.4f} +- {r['sigma']:.4f}  gain/line {r['gain_vs_line']:+.2f}  gain/untr {r['gain_vs_untrained']:+.2f}"
              f"  loss/line {r['loss_vs_line']:+.2f}  x line {r['ratio_to_line']:.2f}")
print('same blocks', res['same_blocks'])
print('student above ensemble', res['student_above_ensemble'])
for n, v in res['verdicts'].items():
    print(n, v['verification'], v['milestone'], v['improves_record'])
