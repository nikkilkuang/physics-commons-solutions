"""Dependence on the message-window size W of the kernel: one overlap point. usage: wtest.py spec p Q a0 U W burn meas seed out"""
import sys, json, time
from pdlib import *
from qrun import weight
spec, p, Q, a0, U, W, burn, meas, seed, out = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8]), int(sys.argv[9]), sys.argv[10]
P = Pop(weight(spec, p), U=U, W=W, seed=seed*1000+W); ab = a0; s = P.step(ab); q = s['q']; n = 0; t0 = time.time()
while q > Q+0.02 and n < 200: s = P.step(ab*(1-min(0.02*n, 0.30))); q = s['q']; n += 1
rec = []
for it in range(burn+meas):
    e = np.clip((Q-q)/max(s['dqda'], 1e-4), -3, 3); ab += 0.3*e; al = ab+0.7*e; s = P.step(al, gs=4 if it >= burn else 0); q = s['q']
    if it >= burn: rec.append((al, q, al*P.eG-s['lz'], P.eG))
r = np.array(rec); b = np.array([x.mean(0) for x in np.array_split(r, 5)]); m = r.mean(0); er = b.std(0, ddof=1)/5**.5
open(out, "a").write(json.dumps(dict(spec=spec, p=p, Q=Q, U=P.U, W=W, seed=seed, alpha=m[0], alpha_err=er[0], q=m[1], Sigma=m[2], Sigma_err=er[2], e=m[3], t=round(time.time()-t0)))+"\n")
