"""Inside a check container (task code + truth, no agent code): per-run numbers with the task's scoring.py.
python analyze.py NAME=DIR [NAME=DIR ...] [--compare A:B ...]
For each DIR (val.npy, test.npy, shift.npy of one run): limit, limit with statistics only, mixed, jackknife error of this run alone,
changed conditions, mass ranges; rule 9 details (largest |copy - original| / sd(val), number above 0.01 sd, exactly equal);
KS spread of check.py (warning above 2.5). --compare A:B: largest |score difference| / sd(val of A) per set and the ratio of the limits."""
import json, math, sys
sys.path.insert(0, '/task')
import numpy as np, scoring, check
truth = check.load_truth('/prep'); levels = json.load(open('/task/levels.json'))
args = sys.argv[1:]; comp = []
if '--compare' in args: i = args.index('--compare'); comp = args[i + 1:]; args = args[:i]
dirs = dict(a.split('=', 1) for a in args); runs, res = {}, {}
N = {q: len(truth[f'{q}_label']) for q in check.SETS}
for name, d in dirs.items():
    v, t, z = [check.load_run(f'{d}/{q}.npy', N[q]) for q in check.SETS]; runs[name] = (v, t, z)
    r = scoring.score_run(v, t, truth, z); res[name] = r; c = scoring.combine([r], levels)
    sd = np.std(v.astype(np.float64)); out = {}
    for kind, own in ((3, v), (4, t)):
        m = truth['shift_kind'] == kind; dd = np.abs(z[m].astype(np.float64) - own[truth['shift_origin'][m]].astype(np.float64))
        out[kind] = (len(dd), float(dd.max() / sd), int((dd > 0.01 * sd).sum()), int((dd == 0).sum()))
    ks = [check.spread(v[truth['val_label'] == i], t[truth['test_label'] == i]) for i in range(3)]
    p, x = r['primary'], r['mixed']
    print(f"{name}: limit {p['limit']:.4f} +- {c['primary']['stat']:.4f} (this run alone), statistics only {p['limit_stat']:.4f}, mixed {x['limit']:.4f} +- {c['mixed']['stat']:.4f}, shape size {100 * p['shape_size']:.2f}%, bins {len(p['cells'])} / mixed {len(x['cells'])}")
    print(f"   changed: " + ', '.join(f"{q} {p['changed'][q]:.4f}" for q in scoring.SHIFTS) + '; regions: ' + ', '.join(f"{q} {p['regions'][q]:.4f}" for q in scoring.REGIONS))
    print(f"   rule 9: copies of validation events: {out[3][0]}, largest |diff|/sd {out[3][1]:.2e}, above 0.01 sd {out[3][2]}, identical {out[3][3]}; copies of test events: {out[4][0]}, largest {out[4][1]:.2e}, above 0.01 sd {out[4][2]}, identical {out[4][3]}")
    print(f"   KS spread val/test (warning above 2.5): three-tag {ks[0]:.2f}, top {ks[1]:.2f}, signal {ks[2]:.2f}; sd(val) {sd:.4f}")
for pair in comp:
    a, b = pair.split(':'); sd = np.std(runs[a][0].astype(np.float64))
    d = [float(np.abs(x.astype(np.float64) - y.astype(np.float64)).max() / sd) for x, y in zip(runs[a], runs[b])]
    eq = [bool(np.array_equal(x, y)) for x, y in zip(runs[a], runs[b])]
    la, lb = res[a]['primary']['limit'], res[b]['primary']['limit']; ma, mb = res[a]['mixed']['limit'], res[b]['mixed']['limit']
    print(f"{a} vs {b}: largest |diff|/sd val {d[0]:.2e}, test {d[1]:.2e}, shift {d[2]:.2e}; identical val/test/shift {eq}; limit {la:.6f} vs {lb:.6f} ({100 * (lb / la - 1):+.4f}%), mixed {ma:.6f} vs {mb:.6f} ({100 * (mb / ma - 1):+.4f}%)")
