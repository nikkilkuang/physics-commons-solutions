"""Learning curve of the final method: eps against the number of training events (runs of subset_fit.py, and all events: the run "full" of the ablation and the mean of the final seeds). The fewer the events, the sooner the network
memorises them, so every amount of data was trained with several numbers of passes and the best one counts. Fit eps(N) = A - B * N^-c, extrapolation to more simulated events.
python learning_final.py [--folder /workspace/runs/learning] [--ablation /workspace/runs/ablation] [--metrics all_metrics.json] [--out figure.png] [--report learning.json] [--test]"""
import argparse, json, os, sys
sys.path.insert(0, '/workspace/code')
import numpy as np
from scipy.optimize import least_squares
ap = argparse.ArgumentParser(); ap.add_argument('--folder', default='/workspace/runs/learning'); ap.add_argument('--ablation', default='/workspace/runs/ablation'); ap.add_argument('--metrics', default='/workspace/submission/validation/all_metrics.json')
ap.add_argument('--out', default=''); ap.add_argument('--report', default=''); ap.add_argument('--test', action='store_true', help='invented numbers, to test the program'); a = ap.parse_args()
WHOLE = 9795199; SIZES = {'sixteenth': 614400, 'eighth': 1228800, 'quarter': 2457600, 'half': 4915200, 'all': WHOLE}; R = {}          # R[size][passes] = eps
m = json.load(open(a.metrics)); mean = lambda g: float(np.mean([v['eps'] for k, v in m.items() if k.startswith(g)])); base = mean('reference')
if a.test: R = {'sixteenth': {4: .405, 8: .410, 16: .38}, 'eighth': {4: .43, 8: .435, 16: .4186}, 'quarter': {8: .455, 16: .4545}, 'half': {8: .470, 16: .4728, 64: .4582}}
else:
    for n in ('sixteenth', 'eighth', 'quarter', 'half'):
        for passes, name in ((2, n + '_2'), (4, n + '_4'), (8, n + '_8'), (16, n + '_16'), (32, n + '_32'), (64, n)):
            p = os.path.join(a.folder, name, 'summary.json')
            if os.path.exists(p): s = json.load(open(p)); assert s['config']['epochs'] == passes; R.setdefault(n, {})[passes] = s['validation']['eps']
full = [json.load(open(p))['validation']['eps'] for p in (os.path.join(a.ablation, n, 'summary.json') for n in ('full', 'full_again')) if os.path.exists(p)]
R['all'] = {**({16: float(np.mean(full))} if full else {}), 64: mean('submission')}
n = [k for k in SIZES if k in R]; N = np.array([SIZES[k] for k in n], float); e = np.array([max(R[k].values()) for k in n]); x = N / WHOLE
f = lambda p, x: p[0] - np.exp(p[1]) * x ** -np.exp(p[2])  # noqa: E731
rep = {'events': N.astype(int).tolist(), 'eps': e.tolist(), 'passes': [max(R[k], key=R[k].get) for k in n], 'runs': {k: {str(p): v for p, v in sorted(R[k].items())} for k in n}, 'l4': 1.3 * base, 'doublings': [round(float(e[i + 1] - e[i]), 5) for i in range(len(e) - 1)]}
if len(e) >= 4:
    best = min((least_squares(lambda p: f(p, x) - e, [e[-1] + s, np.log(s), np.log(c)]) for s in (.01, .03, .1) for c in (.2, .5, 1.)), key=lambda r: r.cost); p = best.x
    rep |= {'limit': float(p[0]), 'exponent': float(np.exp(p[2])), 'rms_of_fit': float(np.sqrt(np.mean((f(p, x) - e) ** 2))), 'eps_2x': float(f(p, 2.)), 'eps_10x': float(f(p, 10.)), 'times_for_l4': float(((p[0] - 1.3 * base) / np.exp(p[1])) ** (-1 / np.exp(p[2]))) if p[0] > 1.3 * base else None}
    # how much the fit can be trusted: the same without the smallest amount of data, and for curves that end 0.001 higher or lower
    alt = []
    for w, d in ((slice(1, None), 0.), (slice(None), .001), (slice(None), -.001)):
        z = e[w].copy(); z[-1] += d; q = min((least_squares(lambda p: f(p, x[w]) - z, [z[-1] + s, np.log(s), np.log(c)]) for s in (.01, .03, .1) for c in (.2, .5, 1.)), key=lambda r: r.cost).x; alt.append([float(f(q, 2.)), float(f(q, 10.)), float(q[0])])
    rep['other_fits_2x_10x_limit'] = alt
print(json.dumps(rep))
if a.report: json.dump(rep, open(a.report, 'w'))
if a.out and len(e) >= 4:
    import figures as F; import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(6.6, 3.5), constrained_layout=True); g = np.geomspace(x[0] * .9, 1, 60); h = np.geomspace(1, 12, 60)
    ax.axhline(1.3 * base, color=F.SOFT, lw=1.5, ls=(0, (6, 4))); ax.text(x[0] * 9.795 * .9, 1.3 * base + .0025, 'L4: +30%', color=F.SOFT, va='bottom'); ax.axhline(1.1 * base, color=F.SOFT, lw=1.5, ls=(0, (6, 4))); ax.text(9.795 * 12, 1.1 * base - .0025, 'L3: +10%', color=F.SOFT, va='top', ha='right')
    ax.plot(g * 9.795, f(p, g), color=F.BLUE, lw=2); ax.plot(h * 9.795, f(p, h), color=F.BLUE, lw=2, ls=(0, (2, 2)), label='extrapolation'); other = [(SIZES[k] / 1e6, v) for k in n for v in R[k].values() if v < max(R[k].values())]
    ax.plot(*zip(*other), 'o', ms=6, mfc='white', mec=F.SOFT, mew=1.4, zorder=3, label='other numbers of passes'); ax.plot(x * 9.795, e, 'o', ms=8, color=F.BLUE, mec='white', mew=1.2, zorder=4, label='best number of passes')
    for i, at, side in ((0, (9, -11), 'left'), (len(x) - 1, (-7, 8), 'right')): ax.annotate(f'{e[i]:.3f}', (x[i] * 9.795, e[i]), xytext=at, textcoords='offset points', color=F.INK, ha=side)
    ax.set_xscale('log'); t = [.5, 1, 2, 5, 10, 20, 50, 100]; ax.set_xticks(t, [f'{v:g}' for v in t]); ax.minorticks_off(); ax.set(xlabel='training events (million)', ylabel='ε on the validation file', xlim=(x[0] * 9.795 * .85, 9.795 * 12.5)); ax.legend(frameon=False, loc='lower right'); fig.savefig(a.out, dpi=170, facecolor='white')
