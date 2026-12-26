# Written by the preparing agent (Claude), not by the solver or the audit agent. Summarizes the (R3) test of this directory.
# R = sup |K(y,y')| / (B w(y) w(y')) over the computed core inside [a0,b0]^2 (field R_w_over_B of sweep_r3.py).
# Pass: no failed case; Wronskian spread <= 1e-6; R <= 10 in every case; with --full also R <= 1 for all |m| >= 32.
# (R3) asserts R <= C with C independent of m, l, alpha and d; these thresholds test boundedness without growth, not a value of C.
# Usage: python summarize_r3.py [--full] FILE.jsonl [FILE.jsonl ...]
import json, sys
full = '--full' in sys.argv
R = [json.loads(l) for f in sys.argv[1:] if f != '--full' for l in open(f)]
bad = [r for r in R if 'error' in r]
ok = [r for r in R if 'error' not in r]
print('cases %d errors %d  m range %d .. %d' % (len(R), len(bad), min(r['m'] for r in R), max(r['m'] for r in R)))
for fam in sorted(set(r['fam'] for r in ok)):
    rs = [r for r in ok if r['fam'] == fam]
    w = max(rs, key=lambda r: r['R_w_over_B'])
    print('%-16s n=%4d  max R=%.3g  at m=%d s=%+d l=%d d=%.3g' % (fam, len(rs), w['R_w_over_B'], w['m'], w['s'], w['l'], w['d']))
w = max(ok, key=lambda r: r['R_w_over_B'])
print('overall max R=%.3g at m=%d s=%+d l=%d d=%.3g' % (w['R_w_over_B'], w['m'], w['s'], w['l'], w['d']))
big = [r['R_w_over_B'] for r in ok if abs(r['m']) >= 32]
if big:
    print('max R over |m| >= 32: %.3g' % max(big))
ws = max(r['Wspread'] for r in ok)
print('largest Wronskian spread %.0e' % ws)
fail = bool(bad) or ws > 1e-6 or w['R_w_over_B'] > 10 or (full and (not big or max(big) > 1))
print('(R3) test:', 'FAIL' if fail else 'PASS')
sys.exit(1 if fail else 0)
