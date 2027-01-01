"""Scheme 1 of solution.md: the diagram classes of Secs. 2.3-2.5 and 4.   usage: scheme.py   (writes ../figures/scheme1.png)"""
import os; os.environ.setdefault('MPLCONFIGDIR', '/tmp/mpl'); import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.patches import Ellipse
HERE = os.path.dirname(os.path.abspath(__file__)); INK, INK2, RULE, SURF = '#191919', '#666666', '#d4d4d4', '#ffffff'; BLUE, ORANGE = '#257de0', '#f47230'
plt.rcParams.update({'font.family': 'sans-serif', 'font.size': 9, 'mathtext.fontset': 'dejavusans', 'savefig.dpi': 200, 'text.color': INK})
f, ax = plt.subplots(figsize=(10.2, 8.85)); W = 102; ax.set(xlim=(0, W), ylim=(4.5, 93)); ax.axis('off'); f.subplots_adjust(0, 0, 1, 1)
def wave(p, q, c=None, col=BLUE, amp=.55, per=1.55, ls='-', lw=1.6):
    """wavy line from p to q, optionally along a quadratic Bezier curve with control point c"""
    p, q = np.array(p, float), np.array(q, float); c = (p+q)/2 if c is None else np.array(c, float); t = np.linspace(0, 1, 600)[:, None]; r = (1-t)**2*p+2*t*(1-t)*c+t**2*q
    d = np.gradient(r, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(r, axis=0), axis=1))]); n = max(1, round(s[-1]/per)); o = amp*np.sin(2*np.pi*n*s/s[-1])
    ax.plot(r[:, 0]-o*d[:, 1], r[:, 1]+o*d[:, 0], color=col, lw=lw, ls=ls, solid_capstyle='round', zorder=2)
def loop(p, R=2.6, up=True, col=BLUE):
    """closed ladder that starts and ends at p"""
    a = np.linspace(-np.pi/2, 1.5*np.pi, 700); n = round(2*np.pi*R/1.55); r = R+.55*np.sin(n*(a+np.pi/2)); s = 1 if up else -1; ax.plot(p[0]+r*np.cos(a), p[1]+s*(R+r*np.sin(a)), color=col, lw=1.6, zorder=2)
def seg(*P): P = np.array(P); ax.plot(P[:, 0], P[:, 1], color=INK, lw=1.3, zorder=1, solid_capstyle='round')
def bubble(x, y, w=7, h=5): ax.add_patch(Ellipse((x, y), w, h, fill=False, ec=INK, lw=1.3, zorder=1)); return (x, y+h/2), (x, y-h/2)
def dot(p, m='o', s=5, c=INK): ax.plot(*p, m, ms=s, color=c, mec=SURF, mew=.6, zorder=4)
def v3(p): dot(p, 'o', 7.5)
def v4(p): dot(p, 's', 8.5)
def ins(p): ax.plot(*p, 'o', ms=10, mfc=SURF, mec=ORANGE, mew=1.6, zorder=5); ax.plot(*p, 'x', ms=5.2, color=ORANGE, mew=1.8, zorder=6)
def bg(p): ax.plot(*p, 'o', ms=7, mfc=SURF, mec=BLUE, mew=1.6, zorder=5)
def leg(p, q, **k): wave(p, q, **k); bg(q)
def txt(x, y, s, c=INK, size=8.6, ha='center', va='center', w='normal'): ax.text(x, y, s, color=c, fontsize=size, ha=ha, va=va, fontweight=w, linespacing=1.35)
def head(y, s): txt(1.5, y, s, ha='left', size=10, w='bold'); ax.plot([1.5, W-1.5], [y-2, y-2], color=RULE, lw=.8)
def rule(x, y0, y1): ax.plot([x, x], [y0, y1], color=RULE, lw=.8)
# a: symbols
y = 90; head(y, 'a  Elements'); y0 = 81
seg((3, y0+1.8), (19, y0+1.8)); seg((3, y0-1.8), (19, y0-1.8)); [seg((x, y0-1.8), (x, y0+1.8)) for x in (6, 9.4, 12.8, 16.2)]; txt(11, y0+4, 'k + q/2', INK2, 7.6); txt(11, y0-4, 'k − q/2', INK2, 7.6); txt(22, y0, '='); wave((24.5, y0), (33.5, y0)); txt(29, y0+4, 'critical ladder χ$_q$', size=8.6); txt(29, y0-4, 'rungs: F$_c$(l), sum over their number', INK2, 7.6)
ins((46, y0+2.6)); txt(48.5, y0+2.6, 'frozen insertion Δσ$^2$', ha='left'); bg((46, y0-2.6)); txt(48.5, y0-2.6, 'amplitude g of the plateau deviation', ha='left')
wave((75, y0+2.6), (81, y0+2.6), col=INK2, ls=(0, (2, 1.4)), lw=1.3); txt(82.5, y0+2.6, 'non-critical ladder', ha='left'); seg((75, y0-2.6), (81, y0-2.6)); txt(82.5, y0-2.6, 'hard line (density correlator)', ha='left', size=8.2)
# b: vertices
y = 73; head(y, 'b  Vertices between ladders, in terms of hard lines'); y0 = 62.3
def serial(x, y, n, gap=7.0, w=5.4, h=3.8, st=1.5):
    c = [x+(i-(n-1)/2)*gap for i in range(n)]; T = [bubble(u, y, w, h) for u in c]; seg((c[0]-w/2-st, y), (c[0]-w/2, y)); [seg((u+w/2, y), (v-w/2, y)) for u, v in zip(c, c[1:])]; seg((c[-1]+w/2, y), (c[-1]+w/2+st, y)); return T
def lab(x, s, **k): txt(x, y0-8.4, s, va='top', **k)
T = serial(9.5, y0, 2); [(wave(t, (t[0], t[1]+4.6)), dot(t)) for t, _ in T]; lab(9.5, 'two bubbles\nin series:  +1'); txt(19.2, y0, '+', size=12)
(t, b), = serial(25.5, y0, 1); wave(t, (t[0], t[1]+4.6)); wave(b, (b[0], b[1]-4.6)); dot(t); dot(b); lab(25.5, 'parallel lines of\none bubble:  −λ'); txt(32.2, y0, '=', size=12); v3((37.3, y0)); wave((37.3, y0), (37.3, y0+5)); wave((37.3, y0), (34.6, y0-4.3)); wave((37.3, y0), (40, y0-4.3)); lab(37.3, 'frozen g:\n1 − λ = 0'); rule(43.5, 50.5, 70)
T = serial(56.2, y0, 3); [(wave(t, (t[0], t[1]+4.6)), dot(t)) for t, _ in T]; lab(56.2, 'a$^3$'); txt(69.3, y0, '+', size=12)
def split(p, s, L=2.9):
    q = (p[0], p[1]+s*L); wave(p, q, col=INK2, ls=(0, (2, 1.4)), lw=1.3, per=1.4); wave(q, (q[0]-2.1, q[1]+s*3.1)); wave(q, (q[0]+2.1, q[1]+s*3.1)); dot(p); dot(q, s=4, c=INK2)
T = serial(79.1, y0, 2); wave(T[0][0], (T[0][0][0], T[0][0][1]+4.6)); dot(T[0][0]); split(T[1][0], 1); lab(79.1, '2 a X'); txt(88.7, y0, '+', size=12)
(t, b), = serial(95, y0, 1); wave(t, (t[0], t[1]+4.6)); dot(t); split(b, -1); lab(94.6, '−2 A$^{(2)}$[a, X]'); txt(66, y0-11.6, 'sum: four-ladder vertex μ$_3$, drawn below as a square', INK2)
# c: with insertion
y = 47.5; head(y, 'c  Loops closed by a frozen insertion'); y0 = 36.6
(t, b), = serial(9.5, y0, 1); q = (17.8, y0); wave(t, q, c=(15.5, y0+5.6)); wave(b, q, c=(15.5, y0-5.6)); dot(t); dot(b); ins(q); txt(11, y0-7.6, 'row 1:  −λ Δσ$^2$∫χ$^2$'); txt(22.4, y0, '+', size=12)
T = serial(33, y0, 2); q = (33, y0+6.6); wave(T[0][0], q, c=(29.6, y0+6.6)); wave(T[1][0], q, c=(36.4, y0+6.6)); dot(T[0][0]); dot(T[1][0]); ins(q); txt(33, y0-7.6, 'row 2:  +Δσ$^2$∫χ$^2$'); txt(22.4, y0-11, 'cancel at λ = 1', w='bold'); rule(43.5, 25, 44.5)
v = (52, y0-1); v4(v); wave(v, (52, y0+6), c=(48.3, y0+2.5)); wave(v, (52, y0+6), c=(55.7, y0+2.5)); ins((52, y0+6)); leg(v, (52, y0-5.3)); txt(53.7, y0-7.6, 'row 3:  +3μ$_3$g Δσ$^2$∫χ$^2$'); txt(53.7, y0-11, 'leading', w='bold'); rule(64, 25, 44.5)
v, u = (74, y0), (88, y0); v4(v); v4(u); wave((69.2, y0), v); wave(v, (81, y0+5.6), c=(76.5, y0+5.2)); wave(u, (81, y0+5.6), c=(85.5, y0+5.2)); wave(v, (81, y0-5.6), c=(76.5, y0-5.2)); wave(u, (81, y0-5.6), c=(85.5, y0-5.2)); wave(v, u); ins((81, y0+5.6)); ins((81, y0-5.6)); leg(u, (93.5, y0)); txt(82, y0-8.2, 'two insertions; cutting them leaves a tree'); txt(82, y0-11, 'all such trees are summed by (E)', w='bold')
# d: without insertion
y = 22; head(y, 'd  Dropped: loops without frozen insertion (rows 4–6), loops with a non-critical line (row 7)'); y0 = 12
P = [(8.5, y0+3.6), (4.8, y0-2.4), (12.2, y0-2.4)]; [wave(P[i], P[(i+1) % 3]) for i in range(3)]; [v3(p) for p in P]; leg(P[0], (8.5, y0+7.2), per=1.3); leg(P[1], (1.7, y0-4.6), per=1.3); leg(P[2], (15.3, y0-4.6), per=1.3); txt(20, y0+.8, 'row 4 (example): zero in the\nstatic equation; changes the\ncoefficient of J, (2.15)', ha='left'); rule(43.5, 5.5, 19.5)
v = (48.3, y0-2.4); v3(v); loop(v, 2.7); txt(52.6, y0+.8, 'row 5:  smaller\nby g$\\mathcal{T}$/Δσ$^2$', ha='left'); rule(63.5, 5.5, 19.5)
v = (68.2, y0-1.2); v4(v); loop(v, 2.7); leg(v, (68.2, y0-5.2)); txt(72.5, y0+.8, 'row 6:  smaller\nby $\\mathcal{T}$/(Δσ$^2$χ)', ha='left'); rule(83, 5.5, 19.5)
v = (87.3, y0-2.6); v3(v); wave(v, (87.3, y0+4), c=(83.7, y0+.7)); wave(v, (87.3, y0+4), c=(90.9, y0+.7), col=INK2, ls=(0, (2, 1.4)), lw=1.3); ins((87.3, y0+4)); txt(91.3, y0+.8, 'row 7:\nsmaller\nby g', ha='left')
f.savefig(os.path.join(HERE, '..', 'figures', 'scheme1.png')); plt.close(f)
