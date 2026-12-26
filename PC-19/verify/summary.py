"""Summary of verify/run.sh (added for this submission; it reads only the outputs of the programs run before it).

    python3 summary.py <directory with the outputs of run.sh>

1. For each certificate, in its default and its --refined mode, it prints the computed bound of each decisive
   inequality next to the threshold it must clear, and the relative margin. All arithmetic is exact (fractions of
   the printed decimals); an interval printed as [m +/- r] is used through its upper end m+r or lower end m-r,
   whichever is the conservative one for the inequality.
2. It compares the cell counts and the stated bounds with the values quoted in proof.md, Part II.
3. It lists the review agent's independent shooting matches for (J1), with their successive ratios.
Exit status 1 if any comparison fails.
"""
import math, os, re, sys
from fractions import Fraction as F

D = sys.argv[1]
fails = []


def txt(name):
    with open(os.path.join(D, name + '.txt'), encoding='utf-8') as f:
        return f.read()


def ball(s):
    """'[m +/- r]' or '[m]' -> (lower, upper) as Fractions."""
    m = re.fullmatch(r'\[\s*([-+0-9.eE]+)(?:\s*\+/-\s*([0-9.eE+-]+))?\s*\]', s.strip())
    mid, rad = F(m.group(1)), F(m.group(2) or 0)
    return mid - rad, mid + rad


def need(ok, what):
    print(('  ok    ' if ok else '  FAIL  ') + what)
    if not ok:
        fails.append(what)


def g(x, n=6):
    return f'{float(x):.{n}g}'


def pct(value, threshold):
    x = 100 * float(F(value) / F(threshold) - 1)
    return f'{x:.3g}% (about {x:.2g}%)'


BALL = r'(\[[^\]]+\])'
print('Decisive inequalities of the interval certificates (computed bound vs required threshold), and cell counts.')
print('"ratio" = threshold / bound, or |bound| / error, as labelled; "margin" = bound / threshold - 1.')
print()

# ---------------------------------------------------------------- n = 3
print('n = 3 (d = 2): matching_certificate.py, (D14) on 2^-13 <= p <= 1 and the tail input (D15)')
EXP3 = {'default': (8933, F('0.00624')), 'refined': (6246, F('0.00588'))}
for mode in ('default', 'refined'):
    s = txt('A0%d_matching_%s' % (1 if mode == 'default' else 2, mode))
    m = re.search(r'Tail input norm ' + BALL + r' upper relative derivative defect ' + BALL, s)
    R, dfc = ball(m.group(1)), ball(m.group(2))
    cells = int(re.search(r'Total (\d+) closed intervals', s).group(1))
    br = re.findall(r'Nonconstant pole bracket ([0-9.]+) ([0-9.]+)', s)
    print(f' {mode}: tail norm R <= {g(R[1])} (needs < 1e-3, ratio {g(F(1, 1000) / R[1], 3)}); '
          f'relative derivative defect <= {g(dfc[1])} (needs < 1/50 = 0.02, ratio {g(F(1, 50) / dfc[1], 3)}); '
          f'{cells} closed cells; {len(br)} nonconstant pole brackets')
    need(R[0] > 0 and R[1] < F(1, 1000) and dfc[1] < F(1, 50), f'n=3 {mode}: 0 < R < 1e-3 and defect < 1/50')
    need(cells == EXP3[mode][0], f'n=3 {mode}: {cells} cells as stated in proof.md ({EXP3[mode][0]})')
    need(dfc[1] < EXP3[mode][1], f'n=3 {mode}: defect below {float(EXP3[mode][1])} as stated in proof.md')
    need(len(br) == 5, 'n=3 %s: five nonconstant pole brackets' % mode)
print()

# ---------------------------------------------------------------- n = 4..8 counts table, and tails
TABLE = {3: (142, 142), 4: (142, 142), 5: (266, 259), 6: (507, 499), 7: (831, 799)}
DEF9 = [297, 183, 185, 189, 196, 202, 211, 215, 222, 279, 347, 357, 364, 371, 379, 592, 982]   # d = 8..24
print('n = 4..7 (d = 3..6): dimension_certificate.py, (H10) on 2^-18 <= p <= 1 and the uniform tail')
worst = {}
for d in range(3, 25):
    for mode in ('default', 'refined'):
        s = txt('A1%02d_dimension_d%d_%s' % (d, d, mode))
        cells = int(re.search(r'counts by octave[ 0-9]* total (\d+)', s).group(1))
        if d <= 6:
            m = re.search(r'tail norm ' + BALL + r' relative derivative defect ' + BALL +
                          r' radial and angular margins ' + BALL + ' ' + BALL, s)
            R, dfc, rad, ang = (ball(m.group(i)) for i in range(1, 5))
            print(f' n={d + 1} {mode}: tail norm <= {g(R[1])} (needs < 1e-6); defect <= {g(dfc[1])} (needs < 1/40); '
                  f'radial, angular margins >= {g(rad[0], 4)}, {g(ang[0], 4)} (need > 0); {cells} cells')
            need(R[0] > 0 and R[1] < F(1, 10 ** 6) and dfc[1] < F(1, 40) and rad[0] > 0 and ang[0] > 0,
                 f'n={d + 1} {mode}: tail conditions')
        elif d == 7:
            m = re.search(r'critical input mW ' + BALL + r' outer error ' + BALL, s)
            mw, err = ball(m.group(1)), ball(m.group(2))[1]
            if mode == 'default':
                print('n = 8 (d = 7): dimension_certificate.py --d 7, sign split on 2^-18 <= p <= 1 and the tail (H11)')
            print(f' n=8 {mode}: input Wronskian mW in [{g(mw[0], 4)}, {g(mw[1], 4)}], outer error <= {g(err)}; '
                  f'mW + error <= {g(mw[1] + err, 4)} (needs < 0; |mW| / error >= {g(-mw[1] / err, 3)}); {cells} cells')
            need(mw[1] + err < 0, f'n=8 {mode}: (H11) mW + error < 0')
            need(F('-9.4e-12') < mw[0] and mw[1] < F('-8.6e-12') and err < F('1.965e-12'),
                 f'n=8 {mode}: mW in (-9.4,-8.6)e-12 and error < 1.965e-12 as stated in proof.md')
        else:
            m = re.search(r'tail upper linear input per amplitude ' + BALL + r' quadratic error per amplitude ' + BALL, s)
            lin, err = ball(m.group(1)), ball(m.group(2))
            if d == 8 and mode == 'default':
                print('n = 9..25 (d = 8..24): dimension_certificate.py, sign split on 2^-18 <= p <= 1 and the tail (H14)')
            ratio = -lin[1] / err[1]
            worst.setdefault(mode, []).append((lin[1], err[1], ratio, d))
            print(f' n={d + 1} {mode}: tail linear input <= {g(lin[1])}, quadratic error <= {g(err[1])} '
                  f'(sum needs < 0; ratio {g(ratio, 3)}); {cells} cells')
            need(lin[1] + err[1] < 0, f'n={d + 1} {mode}: (H14) linear input + error < 0')
        if d in TABLE:
            exp = TABLE[d][0 if mode == 'default' else 1]
            need(cells == exp, f'n={d + 1} {mode}: {cells} cells as in the table of proof.md ({exp})')
        elif mode == 'default':
            need(cells == DEF9[d - 8], f'n={d + 1} default: {cells} cells as listed in proof.md ({DEF9[d - 8]})')
for mode in ('default', 'refined'):
    mx = max(w[0] for w in worst[mode])
    me = max(w[1] for w in worst[mode])
    mr = min(worst[mode], key=lambda w: w[2])
    print(f' n=9..25 {mode}: largest linear input {g(mx)} (proof.md: < -0.00378), largest error {g(me)} '
          f'(proof.md: < 0.000052); smallest ratio {g(mr[2], 3)} at n={mr[3] + 1}')
    need(mx < F('-0.00378') and me < F('0.000052'), f'n=9..25 {mode}: bounds stated in proof.md')
print()

# ---------------------------------------------------------------- n >= 26
print('n >= 26: high_dimension_certificate.py, one box 0 <= 1/n <= 5/128, 0 <= a0 <= 1, 0 <= w(-4) <= 1/2, (H27)')
EXPH = {'default': (3588, 6, 6, 128), 'refined': (3001, 6, 7, 256)}
for mode in ('default', 'refined'):
    s = txt('A9%d_high_dimension_%s' % (0 if mode == 'default' else 1, mode))
    m = re.search(r'Taylor order (\d+), (\d+) steps: (\d+) closed parameter boxes, maximum depth (\d+)', s)
    order, steps, boxes, depth = map(int, m.groups())
    early, late = map(F, re.search(r'Computed extrema of certified bounds: ([-0-9.eE+]+), ([-0-9.eE+]+)\.', s).groups())
    thr = F(1, 1024)
    print(f' {mode} (Taylor order {order}, {steps} steps, {boxes} boxes, depth {depth}):')
    print(f'   early part: largest certified upper bound of z = {g(early, 12)} (needs < -1/16 = -0.0625)')
    print(f'   late part: smallest certified lower bound of max(z,w) = {g(late, 12)} '
          f'(needs > 1/1024 = {g(thr, 10)}); margin {pct(late, thr)} above the threshold')
    need(early < F(-1, 16) and late > thr, f'n>=26 {mode}: (H27) both parts')
    need((boxes, depth, order, steps) == EXPH[mode], f'n>=26 {mode}: {boxes} boxes, depth {depth} as stated in proof.md')
print()

# ---------------------------------------------------------------- review: arb constants
print("Review agent's re-check of the constants of (H14) and (H11) (review/arb_constants.py)")
s = txt('C01_review_arb_constants')
oks = re.findall(r'ok=(True|False)', s)
mx = re.search(r'max over d of 4P\+E\'/m0: ' + BALL, s).group(1)
sup = re.search(r"\(H11\) sup\|P4\|,\|P4'\|,\|B\|,\|B'\| on z in \[-1,0\]: \[([^\]]*)\]", s).group(1)
print(f' (H14), d = 8..24, Arb balls: {oks.count("True")} of {len(oks)} dimensions have P > 0 and 4P+E\'/m0 + err < 0; '
      f'largest 4P+E\'/m0 = {mx}')
print(f' (H11) bounds |P4|, |P4\'|, |B|, |B\'| on [-1,0], sampled on a 20,001-point grid (not an interval bound): {sup}; '
      f'proof.md uses 1, 3, 3, 4')
need(len(oks) == 17 and all(o == 'True' for o in oks), 'review (H14): all 17 dimensions pass')
vals = [F(x.strip().strip("'")) for x in sup.split(',')]
need(all(v <= c for v, c in zip(vals, (1, 3, 3, 4))), 'review (H11): sampled sups below 1, 3, 3, 4')
print()

# ---------------------------------------------------------------- review: (J1) shooting
print("Review agent's independent shooting for (J1) (review/indep_join.py, floating point, not a proof).")
print(' A bisection sign change counts as a match only if all six matching components agree to < 1e-6 (the review\'s')
print(' rule). For (k,d)=(6,3) the review also excludes p < 2e-3, where its double-precision shooting loses resolution.')
run_first = None
m = re.search(r'k=1, d=2 \(floating point\)\n\s+p=([0-9.]+)', txt('B06_check_sphere_construction_default'))
if m:
    run_first = F(m.group(1))
SHOTS = {(1, 2): 'C02', (5, 2): 'C03', (7, 2): 'C04', (6, 3): 'C05'}
PMIN = {(6, 3): F('2e-3')}
for (k, d), tag in SHOTS.items():
    s = txt(f'{tag}_review_indep_join_k{k}_d{d}')
    rows = re.findall(r'p=([0-9.e-]+) A\*=([0-9.]+) .*?mismatch=([0-9.e+-]+) W4\(centre\)=([0-9.-]+)', s)
    pmin = PMIN.get((k, d), F(0))
    good = [(F(p), float(mm), float(w)) for p, a, mm, w in rows if float(mm) < 1e-6 and F(p) >= pmin]
    low = [(F(p), float(mm)) for p, a, mm, w in rows if float(mm) < 1e-6 and F(p) < pmin]
    pred = math.exp(-2 * math.pi / math.sqrt((d + 1) * (7 - d)))
    ratios = [float(good[i + 1][0] / good[i][0]) for i in range(len(good) - 1)]
    print(f' (k,d)=({k},{d}), horizon S^{k + d + 1}: {len(rows)} sign changes, {len(good)} matches: ' +
          ', '.join(f'p={g(p, 10)} (mismatch {mm:.1e}, W4 {w:.3g})' for p, mm, w in good) +
          f'; successive ratios {", ".join(f"{r:.4f}" for r in ratios)}; (J2) predicts {pred:.4f}')
    if low:
        print('   not counted (p < 2e-3): ' + ', '.join(f'p={g(p, 10)} (mismatch {mm:.1e})' for p, mm in low))
    need(len(good) >= 2 and all(w > 0 for _, _, w in good), f'(J1) shooting ({k},{d}): at least two matches, all W4 > 0')
    if (k, d) == (1, 2) and run_first:
        rel = abs(float(good[0][0] / run_first - 1))
        print(f'   first match vs the run\'s check_sphere_construction.py (p={g(run_first, 11)}): relative difference {rel:.1e}')
print()
print('summary:', 'all comparisons passed' if not fails else f'{len(fails)} comparisons FAILED')
sys.exit(1 if fails else 0)
