"""Whole curve of fixed points alpha(q): the target overlap goes down a staircase from Q=.96 to Q=.06 (steps dl: `ramp` iterations of ramp, `hold` of equilibration, `meas` of measurement); alpha is adapted at
every iteration, with a gain slightly above one because the lower branch is unstable.
Checks that alpha(q) has a single minimum and tests the area rule (A): Sigma_d = int_0^{e_d} [alpha(e)-alpha_d] de.
usage: fullcurve.py name spec p a0 U dl seed out"""
import sys, json, time
from pdlib import *
from qrun import weight
name, spec, p, a0, U, dl, seed, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6]), int(sys.argv[7]), sys.argv[8]
f = weight(spec, p); P = Pop(f, U=U, W=512, seed=seed); t0 = time.time(); Q = .96; ab = a0; s = P.step(ab); q = s['q']; n = 0
while q > Q+.01 and n < 100: s = P.step(ab*(1-min(.02*n, .2))); q = s['q']; n += 1
ramp, hold, meas = 5, 7, 10
def step(Q):
    global ab, s, q
    g = max(s['dqda'], 2e-5); e = np.clip((Q-q)/g, -.15*ab, .15*ab); ab += .35*e; al = ab+.85*e; s = P.step(al, gs=4); q = s['q']; return al, q, P.eG, al*P.eG-s['lz']
[step(Q) for _ in range(15)]; rows = []
while Q > .055:
    x = np.array([step(Q) for _ in range(hold+meas)])[hold:]; rows.append(np.r_[x.mean(0), x[:, 0].std(ddof=1)/meas**.5, x[:, 3].std(ddof=1)/meas**.5])
    if rows[-1][1] < .02: break
    for i in range(ramp): step(Q-dl*(i+1)/ramp)
    Q -= dl
r = np.array(rows); i = int(np.argmin(r[:, 0])); K = ks(f)[0]; sg = np.diff(r[:, 0]); mono = bool((sg[i:] > -3*np.hypot(r[i+1:, 4], r[i:-1, 4])).all() and (sg[:i] < 3*np.hypot(r[1:i+1, 4], r[:i, 4])).all())
e = np.r_[r[i:, 2], 0.]; a = np.r_[r[i:, 0], K]; area = -np.sum(np.diff(e)*((a[1:]+a[:-1])/2-a[0]))          # area rule from the fold down to e=0 at alpha_KS
print("%s p=%d U=%d KS %.1f: alpha_min on grid %.3f at q=%.3f Sigma %.4f | single minimum (3 sigma): %s | area rule int (alpha-alpha_d) de = %.4f | last q %.3f alpha %.2f | t %d" % (name, p, P.U, K, r[i, 0], r[i, 1], r[i, 3], mono, area, r[-1, 1], r[-1, 0], time.time()-t0)); print("  q     :", " ".join("%6.3f" % v for v in r[::2, 1])); print("  alpha :", " ".join("%6.2f" % v for v in r[::2, 0])); print("  Sigma :", " ".join("%6.3f" % v for v in r[::2, 3]), flush=True)
open(out, "a").write(json.dumps(dict(name=name, spec=spec, p=p, U=P.U, seed=seed, KS=K, t=round(time.time()-t0), cols="alpha q e Sigma alpha_err Sigma_err", curve=np.round(r, 6).tolist(), area=float(area), single_min=mono))+"\n")
